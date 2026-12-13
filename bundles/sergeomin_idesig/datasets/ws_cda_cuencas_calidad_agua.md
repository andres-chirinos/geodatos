---
type: "Dataset"
title: "cuencas_calidad_agua"
description: "Capa vectorial ws_cda:cuencas_calidad_agua de Catálogo IDESIG de Sergeomin archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "sergeomin_idesig"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_sergeomin_idesig_ws_cda_cuencas_calidad_agua"
    title: "Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_ws_cda_cuencas_calidad_agua)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_cda_cuencas_calidad_agua/metadata.json"
    title: "Metadatos de ws_cda:cuencas_calidad_agua en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_cda_cuencas_calidad_agua/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "cuencas_calidad_agua"
    alt_label:
      - "ws_cda:cuencas_calidad_agua"
      - "geodatosbolivia_sergeomin_idesig_ws_cda_cuencas_calidad_agua"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_ws_cda_cuencas_calidad_agua/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 595255
      sha256: "86536647a20f8ae82ccb09cf5b75ff4a79b94f0eeb3b37bcfd908a239ea05487"
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_ws_cda_cuencas_calidad_agua/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1212744
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/sergeomin_idesig.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_cda_cuencas_calidad_agua/collection.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_cda_cuencas_calidad_agua/datapackage.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_cda_cuencas_calidad_agua/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.879089, -63.001483, -14.629592]
---

# cuencas_calidad_agua

Capa vectorial ws_cda:cuencas_calidad_agua de Catálogo IDESIG de Sergeomin archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ws_cda:cuencas_calidad_agua`[^metadata]
- **Fuente:** [Catálogo IDESIG de Sergeomin](../services/sergeomin_idesig.md)
- **Ítem Archive.org:** [`geodatosbolivia_sergeomin_idesig_ws_cda_cuencas_calidad_agua`](https://archive.org/details/geodatosbolivia_sergeomin_idesig_ws_cda_cuencas_calidad_agua)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-69.644412, -22.879089, -63.001483, -14.629592]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_cda_cuencas_calidad_agua/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_ws_cda_cuencas_calidad_agua) (`https://archive.org/details/geodatosbolivia_sergeomin_idesig_ws_cda_cuencas_calidad_agua`).
[^metadata]: Metadatos de ws_cda:cuencas_calidad_agua en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_cda_cuencas_calidad_agua/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_cda_cuencas_calidad_agua/datapackage.json`).
