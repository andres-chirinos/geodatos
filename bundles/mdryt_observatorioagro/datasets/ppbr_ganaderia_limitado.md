---
type: "Dataset"
title: "GANADERIA_LIMITADO"
description: "Capa vectorial ppbr:GANADERIA_LIMITADO de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_ganaderia_limitado"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_ganaderia_limitado)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ganaderia_limitado/metadata.json"
    title: "Metadatos de ppbr:GANADERIA_LIMITADO en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ganaderia_limitado/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "GANADERIA_LIMITADO"
    alt_label:
      - "ppbr:GANADERIA_LIMITADO"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_ganaderia_limitado"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_ganaderia_limitado/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12533241
      sha256: "76590645e5d977b7408c5d6d02175f7a4e91cfb4bee9eb60ba454a120c5d8d9a"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_ganaderia_limitado/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 30900898
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_ganaderia_limitado/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1838670
      sha256: "392c38f35b0774742663521637e3020dfe5611fb47086dc2fb71391b598f4542"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ganaderia_limitado/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ganaderia_limitado/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ganaderia_limitado/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.71296, -22.900573, -59.837861, -16.591798]
---

# GANADERIA_LIMITADO

Capa vectorial ppbr:GANADERIA_LIMITADO de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:GANADERIA_LIMITADO`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_ganaderia_limitado`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_ganaderia_limitado)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 30
- **Extensión WGS84:** `[-68.71296, -22.900573, -59.837861, -16.591798]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ganaderia_limitado/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_ganaderia_limitado) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_ganaderia_limitado`).
[^metadata]: Metadatos de ppbr:GANADERIA_LIMITADO en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ganaderia_limitado/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ganaderia_limitado/datapackage.json`).
