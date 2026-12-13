---
type: "Dataset"
title: "PASTOREO_Y_RAMONEO"
description: "Capa vectorial ppbr:PASTOREO_Y_RAMONEO de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_pastoreo_y_ramoneo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_pastoreo_y_ramoneo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_pastoreo_y_ramoneo/metadata.json"
    title: "Metadatos de ppbr:PASTOREO_Y_RAMONEO en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_pastoreo_y_ramoneo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "PASTOREO_Y_RAMONEO"
    alt_label:
      - "ppbr:PASTOREO_Y_RAMONEO"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_pastoreo_y_ramoneo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_pastoreo_y_ramoneo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3212683
      sha256: "011c8154753bd9b23718b49f2da114d7d5a322a432d54295e542a327fbd48cad"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_pastoreo_y_ramoneo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7345882
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_pastoreo_y_ramoneo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 484619
      sha256: "e0e105edc0693b6c61686a40ca569da20f575064d3384595531ff9995e9162ab"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_pastoreo_y_ramoneo/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_pastoreo_y_ramoneo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_pastoreo_y_ramoneo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.705892, -20.490667, -58.392318, -16.604275]
---

# PASTOREO_Y_RAMONEO

Capa vectorial ppbr:PASTOREO_Y_RAMONEO de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:PASTOREO_Y_RAMONEO`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_pastoreo_y_ramoneo`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_pastoreo_y_ramoneo)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 15
- **Extensión WGS84:** `[-63.705892, -20.490667, -58.392318, -16.604275]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_pastoreo_y_ramoneo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_pastoreo_y_ramoneo) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_pastoreo_y_ramoneo`).
[^metadata]: Metadatos de ppbr:PASTOREO_Y_RAMONEO en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_pastoreo_y_ramoneo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_pastoreo_y_ramoneo/datapackage.json`).
