        import {workspace} from '../workspace.js';
        import {el} from '../dom.js';

        const page = {
  "title": "人工标注盲测窗",
  "module": "盲测标签",
  "caption": "盲测标签",
  "detail": "人工标过的真雨窗与鸟落窗只供新旧模型同批盲测，不进训练。换版前改了标签就得重测。",
  "path": "/blind_labels",
  "columns": [
    {
      "name": "code",
      "label": "编号"
    },
    {
      "name": "window_code",
      "label": "观测窗"
    },
    {
      "name": "label",
      "label": "标签"
    }
  ],
  "layout": "stack",
  "view": "table",
  "actions": [
    {
      "name": "note_label",
      "label": "抄录盲测标签",
      "path": "/blind_labels/note-label",
      "fields": [
        {
          "name": "code",
          "label": "标签编号",
          "kind": "text",
          "initial": "LABEL-06"
        },
        {
          "name": "window_code",
          "label": "观测窗号",
          "kind": "text",
          "initial": "W-12"
        },
        {
          "name": "label",
          "label": "标签（真雨／鸟落）",
          "kind": "text",
          "initial": "真雨"
        }
      ],
      "help": "标注过的窗不进训练基线，只供盲测。",
      "roles": [
        "operator",
        "reviewer"
      ],
      "success": "已写入"
    },
    {
      "name": "correct_label",
      "label": "更正盲测标签",
      "path": "/blind_labels/correct-label",
      "fields": [
        {
          "name": "code",
          "label": "标签编号",
          "kind": "text",
          "initial": "LABEL-06"
        },
        {
          "name": "label",
          "label": "更正为",
          "kind": "text",
          "initial": "鸟落"
        }
      ],
      "help": "更正先办成就拦住未重测的换版。",
      "roles": [
        "reviewer"
      ],
      "success": "已写入"
    }
  ]
};

        export const {title} = page;
        export const key = "blind_labels";
        export async function render(root, role) {
          await workspace(root, role, page);

        }
