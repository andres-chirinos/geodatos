---
type: "Dataset"
title: "GANADERIA_BOVINA_USO_LIMITADO"
description: "Capa vectorial ppbr:GANADERIA_BOVINA_USO_LIMITADO de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_ganaderia_bovina_uso_limitado"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_ganaderia_bovina_uso_limitado)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ganaderia_bovina_uso_limitado/metadata.json"
    title: "Metadatos de ppbr:GANADERIA_BOVINA_USO_LIMITADO en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ganaderia_bovina_uso_limitado/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "GANADERIA_BOVINA_USO_LIMITADO"
    alt_label:
      - "ppbr:GANADERIA_BOVINA_USO_LIMITADO"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_ganaderia_bovina_uso_limitado"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_ganaderia_bovina_uso_limitado/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 25001648
      sha256: "e26997caee801d678de6df9d696e715afffff7b7eb05e77734d9cfa5bb177994"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_ganaderia_bovina_uso_limitado/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 62341412
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_ganaderia_bovina_uso_limitado/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3231352
      sha256: "3794f36c256308d3fc558222f954d7d91aabf56eebb6c834ebb806a16ed78a69"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ganaderia_bovina_uso_limitado/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ganaderia_bovina_uso_limitado/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ganaderia_bovina_uso_limitado/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.869085, -20.765432, -61.668842, -10.503003]
---

# GANADERIA_BOVINA_USO_LIMITADO

Capa vectorial ppbr:GANADERIA_BOVINA_USO_LIMITADO de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:GANADERIA_BOVINA_USO_LIMITADO`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_ganaderia_bovina_uso_limitado`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_ganaderia_bovina_uso_limitado)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 26
- **Extensión WGS84:** `[-68.869085, -20.765432, -61.668842, -10.503003]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ganaderia_bovina_uso_limitado/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_ganaderia_bovina_uso_limitado) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_ganaderia_bovina_uso_limitado`).
[^metadata]: Metadatos de ppbr:GANADERIA_BOVINA_USO_LIMITADO en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ganaderia_bovina_uso_limitado/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ganaderia_bovina_uso_limitado/datapackage.json`).
