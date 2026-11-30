# Draws the demo sample for the session from the full lessons corpus.
#
# Input (not in the repository): 02_lessons_corpus.xlsx, the cleaned corpus of
# lessons texts from IEG project evaluations.
# Output: icr-lessons/data/texts/<text_id>.txt (one lessons text per file, one
# segment per line) and icr-lessons/data/projects.csv (one row per text).
#
# Run from this folder: Rscript make_sample.R

suppressMessages(library(readxl))

corpus   <- "02_lessons_corpus.xlsx"
out_dir  <- file.path("icr-lessons", "data")
per_group <- 12
set.seed(20261203)

projects <- as.data.frame(read_excel(corpus, sheet = "projects"))
texts    <- as.data.frame(read_excel(corpus, sheet = "texts"))
segments <- as.data.frame(read_excel(corpus, sheet = "segments"))

groups <- c("Infrastructure", "Equitable Growth, Finance and Institutions",
            "Human Development", "Sustainable Development")

# One project per text, completion reports from FY2012 on (cleaner text than the
# older scanned reports), a length that fits on a screen, no quality flags.
texts$n_chars_clean <- as.numeric(texts$n_chars_clean)
ok_texts <- texts[texts$n_projects == "1" & texts$flag_low_info == "0" &
                  texts$flag_truncated_ME == "0" &
                  texts$n_chars_clean >= 900 & texts$n_chars_clean <= 2600, ]
frame <- merge(projects, ok_texts[, c("text_id", "n_chars_clean")], by = "text_id")
frame <- frame[frame$evaluation_type == "ICRR" & as.numeric(frame$evaluation_fy) >= 2012 &
               frame$practice_group %in% groups, ]

picked <- do.call(rbind, lapply(groups, function(g) {
  pool <- frame[frame$practice_group == g, ]
  pool[sample(nrow(pool), per_group), ]
}))
picked <- picked[order(picked$text_id), ]

dir.create(file.path(out_dir, "texts"), recursive = TRUE, showWarnings = FALSE)
unlink(list.files(file.path(out_dir, "texts"), full.names = TRUE))
for (id in picked$text_id) {
  seg <- segments[segments$text_id == id, ]
  seg <- seg[order(as.numeric(seg$seg_n)), ]
  writeLines(enc2utf8(seg$segment_text), file.path(out_dir, "texts", paste0(id, ".txt")), useBytes = TRUE)
}

keep <- c("text_id", "project_id", "project_name", "country", "wb_region",
          "practice_group", "global_practice", "evaluation_fy")
write.csv(picked[, keep], file.path(out_dir, "projects.csv"), row.names = FALSE, fileEncoding = "UTF-8")
cat(nrow(picked), "texts written to", out_dir, "\n")
