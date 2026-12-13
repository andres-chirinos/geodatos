---
type: "Dataset"
title: "Atencion y control de residuos"
description: "Antecion y control de residuos"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_rutas_recoleccion_basura_atencion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_rutas_recoleccion_basura_atencion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutas_recoleccion_basura_atencion/metadata.json"
    title: "Metadatos de sit:rutas_recoleccion_basura_atencion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutas_recoleccion_basura_atencion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-26T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Atencion y control de residuos"
    alt_label:
      - "sit:rutas_recoleccion_basura_atencion"
      - "geodatosbolivia_lapaz_sit_alt_sit_rutas_recoleccion_basura_atencion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_rutas_recoleccion_basura_atencion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 34241
      sha256: "6e3e0d6c6247a7f784335e5285a6111d68a84e8de690d9b0910c57aa7da9e11e"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_rutas_recoleccion_basura_atencion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 173521
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_rutas_recoleccion_basura_atencion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 34941
      sha256: "30bc6462bc0e61c035ff9a06a108c89ec404f75ac3f0eab93c17868722942e40"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutas_recoleccion_basura_atencion/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutas_recoleccion_basura_atencion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutas_recoleccion_basura_atencion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171285, -16.600864, -68.07055, -16.46175]
---

# Atencion y control de residuos

Antecion y control de residuos

## Ficha técnica

- **Capa original:** `sit:rutas_recoleccion_basura_atencion`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_rutas_recoleccion_basura_atencion`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_rutas_recoleccion_basura_atencion)[^archive]
- **Fecha de archivado:** `2026-08-26`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 256
- **Extensión WGS84:** `[-68.171285, -16.600864, -68.07055, -16.46175]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutas_recoleccion_basura_atencion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_rutas_recoleccion_basura_atencion) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_rutas_recoleccion_basura_atencion`).
[^metadata]: Metadatos de sit:rutas_recoleccion_basura_atencion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutas_recoleccion_basura_atencion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutas_recoleccion_basura_atencion/datapackage.json`).
