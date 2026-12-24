// Ke hoach dung hinh cho ban B. Don vi: khung hinh (30 fps) tren ban cat work/cut_B.mp4.
export const FPS = 30;
export const CLIP_FRAMES = 1167; // do dai ban cat
export const END_HOLD = 45; // giu khung cuoi 1,5 giay cho the lua chon
export const TOTAL_FRAMES = CLIP_FRAMES + END_HOLD;
export const END_CARD_FROM = 1110; // 37,0 giay

// Diem noi giua cac doan (khop work/cut_B.layout.json)
export const CUTS = [60, 111, 231, 366, 441, 531, 741, 831, 966, 1056];
// Chuyen chuong co chop sang: sau hook, va khi sang goi thu hai
export const FLASH_CUTS = [60, 741];

export type Zoom = {from: number; to: number; start: number; end: number; origin: string};

// Zoom nhe chi o nhung doan quan trong; origin la diem hut ve phia san pham
export const ZOOMS: Zoom[] = [
  {start: 0, end: 60, from: 1.1, to: 1.02, origin: '38% 55%'},
  {start: 366, end: 441, from: 1.0, to: 1.07, origin: '50% 55%'},
  {start: 621, end: 741, from: 1.0, to: 1.12, origin: '32% 62%'},
  {start: 966, end: 1056, from: 1.0, to: 1.11, origin: '36% 60%'},
];

// Hai cum chu ten san pham hien dang the ten (theo moc bat dau, giay)
export const PRODUCT_LABELS: Record<string, string> = {
  '20.7': 'CHAI SỐ 1',
  '32.2': 'CHAI SỐ 2',
};
