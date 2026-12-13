---
type: "Dataset"
title: "Subestaciones eléctricas de Bolivia_2023"
description: "INFORMACIÓN GRÁFICA DE LAS SUBESTACIONES PARA LA ACTIVIDAD DE DISTRIBUCIÓN DE ENERGÍA ELÉCTRICA, PERTENECIENTES A LAS EMPRESAS GENERADORAS, TRANSMISORAS Y DISTRIBUIDORAS, PROYECCIÓN GEOGRÁFICA, BOLIVIA SUBESTACIONES DE TRANSMISIÓN Y DISTRIBUCIÓN PARA LA DISTRIBUCIÓN DE ENERGIA ELECTRICA, SUBESTACIO…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_bea3406c614b40eff3b8416664108691"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_bea3406c614b40eff3b8416664108691)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_bea3406c614b40eff3b8416664108691/metadata.json"
    title: "Metadatos de geonode:subestaciones_bea3406c614b40eff3b8416664108691 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_bea3406c614b40eff3b8416664108691/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Subestaciones eléctricas de Bolivia_2023"
    alt_label:
      - "geonode:subestaciones_bea3406c614b40eff3b8416664108691"
      - "geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_bea3406c614b40eff3b8416664108691"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_bea3406c614b40eff3b8416664108691/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 29022
      sha256: "2b7dd709541857fb1dd62b094981226ecea7ff56c77d2a563df9a556b191d215"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_bea3406c614b40eff3b8416664108691/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 119582
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_bea3406c614b40eff3b8416664108691/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 34497
      sha256: "e4f52fd5c4b26600d00466e82da1d8cb1d2735106d66a423c0fb747182e115af"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_bea3406c614b40eff3b8416664108691/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_bea3406c614b40eff3b8416664108691/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_bea3406c614b40eff3b8416664108691/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034084, -22.721375, -60.888853, -14.339334]
---

# Subestaciones eléctricas de Bolivia_2023

INFORMACIÓN GRÁFICA DE LAS SUBESTACIONES PARA LA ACTIVIDAD DE DISTRIBUCIÓN DE ENERGÍA ELÉCTRICA, PERTENECIENTES A LAS EMPRESAS GENERADORAS, TRANSMISORAS Y DISTRIBUIDORAS, PROYECCIÓN GEOGRÁFICA, BOLIVIA SUBESTACIONES DE TRANSMISIÓN Y DISTRIBUCIÓN PARA LA DISTRIBUCIÓN DE ENERGIA ELECTRICA, SUBESTACIONES, GEOGRÁFICA, BOLIVIA INFORMACIÓN ORIGINAL MANEJADA EN BASES DE DATOS GEOGRÁFICAS DE ESRI, EN ADMINISTRADOR DE BASE DE DATOS POSTGRESQL

## Ficha técnica

- **Capa original:** `geonode:subestaciones_bea3406c614b40eff3b8416664108691`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_bea3406c614b40eff3b8416664108691`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_bea3406c614b40eff3b8416664108691)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 235
- **Extensión WGS84:** `[-69.034084, -22.721375, -60.888853, -14.339334]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_bea3406c614b40eff3b8416664108691/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_bea3406c614b40eff3b8416664108691) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_bea3406c614b40eff3b8416664108691`).
[^metadata]: Metadatos de geonode:subestaciones_bea3406c614b40eff3b8416664108691 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_bea3406c614b40eff3b8416664108691/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_bea3406c614b40eff3b8416664108691/datapackage.json`).
