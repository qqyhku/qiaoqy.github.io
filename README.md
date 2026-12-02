# Qiyuan Qiao's Personal Website

My personal academic website built with Jekyll and the Minimal Light theme.

🌐 **Website**: [qiaoqiyuan.com](https://qiaoqiyuan.com/)

## About

Ph.D. student at HKU's School of Computing and Data Science, working on robotic grasping and manipulation.

## Tech Stack

- **Framework**: Jekyll
- **Theme**: [Minimal Light](https://github.com/yaoyao-liu/minimal-light) (customized)
- **Hosting**: GitHub Pages
- **Domain**: Custom domain

## Customizations

- Added Chinese name display (乔启元) and custom vector light/dark favicons
- Structured publications into Selected Publications and Collaborative Works & Patents
- Accessible section navigation (including Services & CV), WeChat clipboard copy status, and `Person` JSON-LD metadata
- Publication thumbnails from the original papers, displayed without cropping

## Local Development

```bash
gem install jekyll bundler
bundle install
bundle exec jekyll serve
```

Visit `http://localhost:4000`

## Configuration

Edit `_config.yml` for personal info (including `avatar` for the page portrait and `og_image` for the hidden social-preview cover card) and `_data/publications.yml` for publications. Update `assets/files/curriculum_vitae.pdf` after compiling the CV from `_cv/Qiyuan_Qiao_CV.tex`; CV download links automatically save as `Qiyuan_Qiao_CV_<YYYY-MM-DD>.pdf` using the PDF's embedded generation date (`cv_updated` in `_config.yml` provides the no-JS fallback).

Edit `index.md` for the biography, news, research interests, and education, and `_includes/services.md` for academic services. Shared layout refinements live in `assets/css/homepage.css`.

Add publications at the top of `main` in `_data/publications.yml`. Entries appear under **Selected Publications** by default; set `selected: false` on secondary collaborative works or patents to list them compactly under **Collaborative Works & Patents**. Use `arxiv` for the abstract page, `pdf` for the PDF, `video` for a demo video, `code` for a repository, and `page` for a project website. Set `page_label: "Paper"` for a publisher/DOI link or `page_label: "Patent"` for a patent. Add descriptive `image_alt` text when adding a thumbnail. Conference acceptance status is maintained manually from the author's updates.

The thumbnail for Physical Diffusion Policy shows the grape-grasping comparison from [Figure 3](https://arxiv.org/html/2611.04493v1#S5.F3). The thumbnails for Reverse to Advance and AdaWorldPolicy each show Figure 1 from the corresponding paper. [Reverse to Advance](https://arxiv.org/abs/2607.13455) · [AdaWorldPolicy](https://arxiv.org/abs/2602.20057)

Before publishing, run `bundle exec jekyll build` and preview at desktop and mobile widths in both light and dark mode. GitHub Pages builds and deploys updates pushed to `main`.

## License

Based on [Minimal Light](https://github.com/yaoyao-liu/minimal-light) theme (MIT License).
