---
type: "Dataset"
title: "CULTIVOS_INDUSTRIALES_Y_DE_CONSUMO"
description: "Capa vectorial ppbr:CULTIVOS_INDUSTRIALES_Y_DE_CONSUMO de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_industriales_y_de_consumo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_industriales_y_de_consumo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_industriales_y_de_consumo/metadata.json"
    title: "Metadatos de ppbr:CULTIVOS_INDUSTRIALES_Y_DE_CONSUMO en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_industriales_y_de_consumo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CULTIVOS_INDUSTRIALES_Y_DE_CONSUMO"
    alt_label:
      - "ppbr:CULTIVOS_INDUSTRIALES_Y_DE_CONSUMO"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_industriales_y_de_consumo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_industriales_y_de_consumo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3178897
      sha256: "69a56c6b328b253c1d93805e8e041bcc06b9a166018bf33251b8de0a66ab5780"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_industriales_y_de_consumo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7160384
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_industriales_y_de_consumo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 453993
      sha256: "8fff6b81acc7aaae4c442b2d5868768db8784cf85a8ade774e4909d39ffac328"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_industriales_y_de_consumo/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_industriales_y_de_consumo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_industriales_y_de_consumo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.611375, -21.669507, -63.805383, -14.685617]
---

# CULTIVOS_INDUSTRIALES_Y_DE_CONSUMO

Capa vectorial ppbr:CULTIVOS_INDUSTRIALES_Y_DE_CONSUMO de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:CULTIVOS_INDUSTRIALES_Y_DE_CONSUMO`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_industriales_y_de_consumo`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_industriales_y_de_consumo)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 33
- **Extensión WGS84:** `[-68.611375, -21.669507, -63.805383, -14.685617]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_industriales_y_de_consumo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_industriales_y_de_consumo) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_industriales_y_de_consumo`).
[^metadata]: Metadatos de ppbr:CULTIVOS_INDUSTRIALES_Y_DE_CONSUMO en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_industriales_y_de_consumo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_industriales_y_de_consumo/datapackage.json`).
