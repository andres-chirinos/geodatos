---
type: "Dataset"
title: "EXPLOTACION_DE_YACIMIENTOS_MINEROS"
description: "Capa vectorial ppbr:EXPLOTACION_DE_YACIMIENTOS_MINEROS de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mdryt_observatorioagro"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_explotacion_de_yacimientos_mineros"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_explotacion_de_yacimientos_mineros)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_explotacion_de_yacimientos_mineros/metadata.json"
    title: "Metadatos de ppbr:EXPLOTACION_DE_YACIMIENTOS_MINEROS en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_explotacion_de_yacimientos_mineros/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "EXPLOTACION_DE_YACIMIENTOS_MINEROS"
    alt_label:
      - "ppbr:EXPLOTACION_DE_YACIMIENTOS_MINEROS"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_explotacion_de_yacimientos_mineros"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_explotacion_de_yacimientos_mineros/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 30621605
      sha256: "4ef158613644571f48ca643374fe308fe438be997a904b9e099e0692ac404e11"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_explotacion_de_yacimientos_mineros/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 76310891
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_explotacion_de_yacimientos_mineros/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4464989
      sha256: "a8a8ad998fb4c206135e88e60bb09823acec2f023d2c858820595b0368246c48"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mdryt_observatorioagro.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_explotacion_de_yacimientos_mineros/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_explotacion_de_yacimientos_mineros/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_explotacion_de_yacimientos_mineros/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.64573, -22.466188, -61.944309, -13.441767]
---

# EXPLOTACION_DE_YACIMIENTOS_MINEROS

Capa vectorial ppbr:EXPLOTACION_DE_YACIMIENTOS_MINEROS de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:EXPLOTACION_DE_YACIMIENTOS_MINEROS`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_explotacion_de_yacimientos_mineros`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_explotacion_de_yacimientos_mineros)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 235
- **Extensión WGS84:** `[-69.64573, -22.466188, -61.944309, -13.441767]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_explotacion_de_yacimientos_mineros/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_explotacion_de_yacimientos_mineros) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_explotacion_de_yacimientos_mineros`).
[^metadata]: Metadatos de ppbr:EXPLOTACION_DE_YACIMIENTOS_MINEROS en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_explotacion_de_yacimientos_mineros/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_explotacion_de_yacimientos_mineros/datapackage.json`).
