---
type: "Dataset"
title: "BENI_MAIZ"
description: "Capa vectorial bolivia:BENI_MAIZ de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_beni_maiz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_beni_maiz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_beni_maiz/metadata.json"
    title: "Metadatos de bolivia:BENI_MAIZ en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_beni_maiz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "BENI_MAIZ"
    alt_label:
      - "bolivia:BENI_MAIZ"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_beni_maiz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_beni_maiz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15434315
      sha256: "9711952e584c5a83ec3ab27ec7349844673565414dae198cef7753ca0eab45e5"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_beni_maiz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 63230154
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_beni_maiz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6347114
      sha256: "56b365f072bd175488e8c1235d7544ce7732f1a1b6510984e61e723df68afb70"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_beni_maiz/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_beni_maiz/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_beni_maiz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.672951, -15.892455, -63.386564, -14.137057]
---

# BENI_MAIZ

Capa vectorial bolivia:BENI_MAIZ de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:BENI_MAIZ`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_beni_maiz`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_beni_maiz)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 95676
- **Extensión WGS84:** `[-64.672951, -15.892455, -63.386564, -14.137057]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_beni_maiz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_beni_maiz) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_beni_maiz`).
[^metadata]: Metadatos de bolivia:BENI_MAIZ en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_beni_maiz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_beni_maiz/datapackage.json`).
