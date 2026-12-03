# Qiyuan Qiao's academic homepage

Research, publications, and academic activities at [qiaoqiyuan.com](https://qiaoqiyuan.com/). GitHub Pages publishes the site from `main` using Jekyll and the [Minimal Light theme](https://github.com/yaoyao-liu/minimal-light).

## Update the site

- Edit `index.md` for the biography, news, and education, or `_config.yml` for profile details and links.
- Update `_data/publications.yml` for publications and `_includes/services.md` for academic service.
- After compiling the CV, run `python _scripts/update_cv.py _cv/Qiyuan_Qiao_CV.pdf` with `pdfinfo` installed. The script uses the PDF’s year and month to name the preview file and updates the homepage link.

## Preview locally

With Ruby and Bundler installed, run the following commands and open [localhost:4000](http://localhost:4000/).

```sh
bundle install
bundle exec jekyll serve
```
