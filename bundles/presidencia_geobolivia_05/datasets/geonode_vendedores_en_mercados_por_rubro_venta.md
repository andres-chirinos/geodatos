---
type: "Dataset"
title: "Vendedores en Mercados por Rubro de Venta Según Distrito, Anuario Estadístico 2018"
description: "El mapa muestra la cantidad de vendedores en mercados por rubro de venta (abarrotes, artículos de bazar, carnes y pescados, comidas y refrescos, flores y plantas, friales, legumbres y frutas, pan y galletas, productos lácteos, varios) según distrito. Elaborado por la Dirección de Investigación e In…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vendedores_en_mercados_por_rubro_venta"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vendedores_en_mercados_por_rubro_venta)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vendedores_en_mercados_por_rubro_venta/metadata.json"
    title: "Metadatos de geonode:vendedores_en_mercados_por_rubro_venta en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vendedores_en_mercados_por_rubro_venta/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vendedores en Mercados por Rubro de Venta Según Distrito, Anuario Estadístico 2018"
    alt_label:
      - "geonode:vendedores_en_mercados_por_rubro_venta"
      - "geodatosbolivia_presidencia_geobolivia_geonode_vendedores_en_mercados_por_rubro_venta"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vendedores_en_mercados_por_rubro_venta/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 165272
      sha256: "5dc6a0263c47e80d28122d6a30cedac77fddb5e4118b880951f9c3dca5a57857"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vendedores_en_mercados_por_rubro_venta/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 467816
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vendedores_en_mercados_por_rubro_venta/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 52556
      sha256: "364affd9831e4a0699f520493c856c71778a4639606295741af2bb45307d5341"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vendedores_en_mercados_por_rubro_venta/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vendedores_en_mercados_por_rubro_venta/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vendedores_en_mercados_por_rubro_venta/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261104, -16.608977, -67.623439, -15.496734]
---

# Vendedores en Mercados por Rubro de Venta Según Distrito, Anuario Estadístico 2018

El mapa muestra la cantidad de vendedores en mercados por rubro de venta (abarrotes, artículos de bazar, carnes y pescados, comidas y refrescos, flores y plantas, friales, legumbres y frutas, pan y galletas, productos lácteos, varios) según distrito. Elaborado por la Dirección de Investigación e Información Municipal. Dato obtenido del geoportal IDE La Paz en fecha octubre del 2022.

## Ficha técnica

- **Capa original:** `geonode:vendedores_en_mercados_por_rubro_venta`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_vendedores_en_mercados_por_rubro_venta`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vendedores_en_mercados_por_rubro_venta)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 23
- **Extensión WGS84:** `[-68.261104, -16.608977, -67.623439, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vendedores_en_mercados_por_rubro_venta/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vendedores_en_mercados_por_rubro_venta) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vendedores_en_mercados_por_rubro_venta`).
[^metadata]: Metadatos de geonode:vendedores_en_mercados_por_rubro_venta en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vendedores_en_mercados_por_rubro_venta/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vendedores_en_mercados_por_rubro_venta/datapackage.json`).
