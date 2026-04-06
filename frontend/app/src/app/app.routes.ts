import { About } from "./pages/about/about";
import { Boutique } from "./pages/boutique/boutique";
import { Contact } from "./pages/contact/contact";
import { Home } from "./pages/home/home";
import { Routes } from '@angular/router';
import { SingleProduct } from "./pages/single-product/single-product";
import { authGuard } from "./authGuard/auth-guard";

export const productIds = ['cadre', 'ruche', 'miel'];

export const routes: Routes = [
  { path: '', component: Home },
  { path: 'boutique', component: Boutique },
  { path: 'a-propos', component: About },
  { path: 'contact', component: Contact },
  {
    path: 'panier',
    loadComponent: () => import('./pages/panier/panier').then(m => m.Panier)
  },
  {
    path: 'dashboard',
    loadComponent: () => import('./pages/dashboard/dashboard').then(m => m.Dashboard),
    canActivate: [authGuard]
  },
  {
    path: 'categories',
    loadComponent: () => import('./pages/category-management/category-management').then(m => m.CategoryManagement),
    canActivate: [authGuard]
  },
  {
    path: 'products',
    loadComponent: () => import('./pages/product-management/product-management').then(m => m.ProductManagement),
    canActivate: [authGuard]
  },
  {
    path: 'orders',
    loadComponent: () => import('./pages/order-management/order-management').then(m => m.OrderManagement),
    canActivate: [authGuard]
  },
  {
    path: 'stories',
    loadComponent: () => import('./pages/story-management/story-management').then(m => m.StoryManagement),
    canActivate: [authGuard]
  },
  { path: 'product/:slug', component: SingleProduct },
  {
    path: 'Conseils-Essentiels-pour-Bien-Demarrer-un-Rucher-en-Tunisie',
    loadComponent: () => import('./pages/blogs/debuteren-apiculture/debuteren-apiculture').then(m => m.DebuterenApiculture)
  },
  {
    path: 'Les-Meilleures-Pratiques-pour-Entretenir-vos-Abeilles-en-Ete-en-Tunisie',
    loadComponent: () => import('./pages/blogs/entretiendes-ruches/entretiendes-ruches').then(m => m.EntretiendesRuches)
  },
  {
    path: 'Les-Varietes-de-Miel-Tunisien-a-Decouvrir-et-Leurs-Bienfaits',
    loadComponent: () => import('./pages/blogs/bienfaitsdu-miel/bienfaitsdu-miel').then(m => m.BienfaitsduMiel)
  },
  {
    path: 'images',
    loadComponent: () => import('./pages/images/images').then(m => m.Images),
    canActivate: [authGuard]
  },
  {
    path: 'client-order-view',
    loadComponent: () => import('./pages/client-order-view/client-order-view').then(m => m.ClientOrderView)
  },
  {
    path: 'login',
    loadComponent: () => import('./auth/login/login').then(m => m.Login)
  },
  { path: '**', redirectTo: '', pathMatch: 'full' }
];