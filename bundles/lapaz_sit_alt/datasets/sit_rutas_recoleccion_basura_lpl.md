---
type: "Dataset"
title: "Rutas de recoleccion de basura LPL"
description: "Rutas de recolección de basura empresa La Paz Limpia"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_rutas_recoleccion_basura_lpl"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_rutas_recoleccion_basura_lpl)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutas_recoleccion_basura_lpl/metadata.json"
    title: "Metadatos de sit:rutas_recoleccion_basura_lpl en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutas_recoleccion_basura_lpl/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-25T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Rutas de recoleccion de basura LPL"
    alt_label:
      - "sit:rutas_recoleccion_basura_lpl"
      - "geodatosbolivia_lapaz_sit_alt_sit_rutas_recoleccion_basura_lpl"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_rutas_recoleccion_basura_lpl/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 419799
      sha256: "f43d94f11ae90a81b860204b9baaec744580d593ec92b6414798c5c54557e641"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_rutas_recoleccion_basura_lpl/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1133719
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_rutas_recoleccion_basura_lpl/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 155831
      sha256: "d4cd396c16cd07f73653cf45811ed49fcbd74324bd323886618d7e72e7cff768"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutas_recoleccion_basura_lpl/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutas_recoleccion_basura_lpl/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutas_recoleccion_basura_lpl/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170892, -16.602511, -68.019137, -16.442864]
---

# Rutas de recoleccion de basura LPL

Rutas de recolección de basura empresa La Paz Limpia

## Ficha técnica

- **Capa original:** `sit:rutas_recoleccion_basura_lpl`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_rutas_recoleccion_basura_lpl`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_rutas_recoleccion_basura_lpl)[^archive]
- **Fecha de archivado:** `2026-08-25`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 504
- **Extensión WGS84:** `[-68.170892, -16.602511, -68.019137, -16.442864]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutas_recoleccion_basura_lpl/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_rutas_recoleccion_basura_lpl) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_rutas_recoleccion_basura_lpl`).
[^metadata]: Metadatos de sit:rutas_recoleccion_basura_lpl en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutas_recoleccion_basura_lpl/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutas_recoleccion_basura_lpl/datapackage.json`).
