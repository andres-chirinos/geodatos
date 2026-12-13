---
type: "Dataset"
title: "PAPS_II_2020_2"
description: "Capa vectorial ppbr:PAPS_II_2020_2 de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_paps_ii_2020_2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_paps_ii_2020_2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_paps_ii_2020_2/metadata.json"
    title: "Metadatos de ppbr:PAPS_II_2020_2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_paps_ii_2020_2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "PAPS_II_2020_2"
    alt_label:
      - "ppbr:PAPS_II_2020_2"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_paps_ii_2020_2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_paps_ii_2020_2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 40395
      sha256: "c1677259638410434132b1e653f1db8e4676f32a111a9ba482a2bec5f3b27af0"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_paps_ii_2020_2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 283003
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_paps_ii_2020_2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 33015
      sha256: "5dd395969ef1900fc3f587ca27e410b5808307dd333246f75a80703645a09afc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_paps_ii_2020_2/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_paps_ii_2020_2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_paps_ii_2020_2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.895323, -17.217368, -64.535149, -16.492556]
---

# PAPS_II_2020_2

Capa vectorial ppbr:PAPS_II_2020_2 de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:PAPS_II_2020_2`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_paps_ii_2020_2`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_paps_ii_2020_2)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 662
- **Extensión WGS84:** `[-65.895323, -17.217368, -64.535149, -16.492556]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_paps_ii_2020_2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_paps_ii_2020_2) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_paps_ii_2020_2`).
[^metadata]: Metadatos de ppbr:PAPS_II_2020_2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_paps_ii_2020_2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_paps_ii_2020_2/datapackage.json`).
