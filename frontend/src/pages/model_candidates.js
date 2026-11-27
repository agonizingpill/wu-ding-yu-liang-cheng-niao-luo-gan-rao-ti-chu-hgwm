        import {workspace} from '../workspace.js';
        import {el} from '../dom.js';

        const page = {
  "title": "按秤训练候选模型",
  "module": "候选模型",
  "caption": "候选模型",
  "detail": "按秤架训练候选判别模型，盲测窗不进训练基线。试跑期间照旧用当前版判分。",
  "path": "/model_candidates",
  "columns": [
    {
      "name": "code",
      "label": "编号"
    },
    {
      "name": "gauge",
      "label": "秤架"
    },
    {
      "name": "params",
      "label": "模型参数"
    },
    {
      "name": "baseline",
      "label": "基线窗数"
    },
    {
      "name": "token",
      "label": "训练任务"
    }
  ],
  "layout": "split",
  "view": "grid",
  "actions": [
    {
      "name": "train_candidate",
      "label": "训练候选模型",
      "path": "/model_candidates/train",
      "fields": [
        {
          "name": "gauge",
          "label": "秤架",
          "kind": "text",
          "initial": "G-SCI"
        },
        {
          "name": "held_out",
          "label": "留出窗数",
          "kind": "int",
          "initial": 12
        },
        {
          "name": "quantile",
          "label": "分位阈值",
          "kind": "float",
          "initial": 0.95
        },
        {
          "name": "random_state",
          "label": "随机种子",
          "kind": "int",
          "initial": 24
        }
      ],
      "help": "训练基线自动排除人工标注的盲测窗。",
      "roles": [
        "operator",
        "reviewer"
      ],
      "success": "已写入"
    },
    {
      "name": "register_candidate",
      "label": "登记候选模型",
      "path": "/model_candidates/register",
      "fields": [
        {
          "name": "code",
          "label": "候选编号",
          "kind": "text",
          "initial": "CAND-01"
        },
        {
          "name": "token",
          "label": "训练任务",
          "kind": "token",
          "initial": ""
        }
      ],
      "help": "登记训练完成的候选模型，供试跑测评。",
      "roles": [
        "reviewer"
      ],
      "success": "已写入"
    }
  ]
};

        export const {title} = page;
        export const key = "model_candidates";
        export async function render(root, role) {
          await workspace(root, role, page);

        }
