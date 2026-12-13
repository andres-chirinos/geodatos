---
type: "Dataset"
title: "IPDSA_PERIURB"
description: "Capa vectorial ppbr:IPDSA_PERIURB de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_ipdsa_periurb"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_ipdsa_periurb)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ipdsa_periurb/metadata.json"
    title: "Metadatos de ppbr:IPDSA_PERIURB en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ipdsa_periurb/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "IPDSA_PERIURB"
    alt_label:
      - "ppbr:IPDSA_PERIURB"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_ipdsa_periurb"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_ipdsa_periurb/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 22998
      sha256: "7744979c3faa2413eb36fd7680914f0056a163e48c4662037855c3979fab6256"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_ipdsa_periurb/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 95055
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_ipdsa_periurb/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26127
      sha256: "0bf27800df5d668753a711c6d65ce0fbb25de38d5ede3c1f6cde4efc6c4c2905"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ipdsa_periurb/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ipdsa_periurb/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ipdsa_periurb/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.766667, -22.732056, -59.683334, -10.825806]
---

# IPDSA_PERIURB

Capa vectorial ppbr:IPDSA_PERIURB de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:IPDSA_PERIURB`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_ipdsa_periurb`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_ipdsa_periurb)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 63
- **Extensión WGS84:** `[-68.766667, -22.732056, -59.683334, -10.825806]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ipdsa_periurb/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_ipdsa_periurb) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_ipdsa_periurb`).
[^metadata]: Metadatos de ppbr:IPDSA_PERIURB en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ipdsa_periurb/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ipdsa_periurb/datapackage.json`).
