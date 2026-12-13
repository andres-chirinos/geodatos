---
type: "Dataset"
title: "PISCICOLA_Y_CAPTACION_DE_AGUA"
description: "Capa vectorial ppbr:PISCICOLA_Y_CAPTACION_DE_AGUA de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_piscicola_y_captacion_de_agua"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_piscicola_y_captacion_de_agua)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_piscicola_y_captacion_de_agua/metadata.json"
    title: "Metadatos de ppbr:PISCICOLA_Y_CAPTACION_DE_AGUA en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_piscicola_y_captacion_de_agua/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "PISCICOLA_Y_CAPTACION_DE_AGUA"
    alt_label:
      - "ppbr:PISCICOLA_Y_CAPTACION_DE_AGUA"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_piscicola_y_captacion_de_agua"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_piscicola_y_captacion_de_agua/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12140701
      sha256: "aab72d4ea88ffa898286f98f37abc170720baad499c52221c9c173cfaa4eedea"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_piscicola_y_captacion_de_agua/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 29735189
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_piscicola_y_captacion_de_agua/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2184364
      sha256: "a797761fa22f719ccf7b15a8a82e681cbcc398681fb5b8c0a36a0660e60d5670"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_piscicola_y_captacion_de_agua/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_piscicola_y_captacion_de_agua/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_piscicola_y_captacion_de_agua/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.56209, -22.88048, -57.473457, -9.67792]
---

# PISCICOLA_Y_CAPTACION_DE_AGUA

Capa vectorial ppbr:PISCICOLA_Y_CAPTACION_DE_AGUA de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:PISCICOLA_Y_CAPTACION_DE_AGUA`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_piscicola_y_captacion_de_agua`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_piscicola_y_captacion_de_agua)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 271
- **Extensión WGS84:** `[-69.56209, -22.88048, -57.473457, -9.67792]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_piscicola_y_captacion_de_agua/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_piscicola_y_captacion_de_agua) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_piscicola_y_captacion_de_agua`).
[^metadata]: Metadatos de ppbr:PISCICOLA_Y_CAPTACION_DE_AGUA en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_piscicola_y_captacion_de_agua/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_piscicola_y_captacion_de_agua/datapackage.json`).
