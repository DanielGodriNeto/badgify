# README layout

```html
### Certifications

<table>
  <tr>
    <td width="25%" align="center" valign="top">
      <a href="VERIFY_URL"><img src="./certificates/NAME.png" width="110" height="110" alt="Course" title="Course"></a><br>
      <b>Course</b><br>
      Issuer, month year. One line on what it covers.
    </td>
    <!-- 3 more cells, 4 different issuers -->
  </tr>
</table>

<details>
<summary><b>More certifications (N)</b></summary>
<br>

**Issuer, courses** (date). What the links open.

<a href="URL"><img src="./certificates/NAME.png" width="110" height="110" alt="..." title="..."></a> <a ...>...</a>

</details>
```

Rules
- N is the count of badges inside the dropdown. Recount after every change.
- Featured picks: the most relevant to the target jobs, one per issuer, official-looking first.
- Blank line after `<summary>` block and between markdown and HTML, or GitHub will not parse markdown inside `<details>`.
- No `<sub>` in cells. Images separated by a space inside a paragraph so they wrap.
- Use relative image paths; `mockup.py` resolves them with a `<base>` to the local repo.
- Link targets: verify URL > proof image with only name/course/date > nothing. Never a PDF with third-party data.
- Verification: `mockup.py` collapsed, then `--open`, then `--dark`; check wrap at 110px and that no image is broken.
- Preserve the file's line endings when editing (check for CRLF).
