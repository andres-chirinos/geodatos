---
type: "Dataset"
title: "SILVOPASTORIL"
description: "Capa vectorial ppbr:SILVOPASTORIL de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_silvopastoril"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_silvopastoril)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_silvopastoril/metadata.json"
    title: "Metadatos de ppbr:SILVOPASTORIL en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_silvopastoril/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "SILVOPASTORIL"
    alt_label:
      - "ppbr:SILVOPASTORIL"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_silvopastoril"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_silvopastoril/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10826144
      sha256: "76ac3973869d28e212143e48b362cd474a28b3fae00b8a8bbe68212d1c327bef"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_silvopastoril/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26768494
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_silvopastoril/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2266873
      sha256: "2816f0b55188c17ad14079cb66dd8400ac2a7cf5a0b7da696dda52266a214a04"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_silvopastoril/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_silvopastoril/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_silvopastoril/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.69397, -22.196086, -59.141277, -16.589866]
---

# SILVOPASTORIL

Capa vectorial ppbr:SILVOPASTORIL de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:SILVOPASTORIL`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_silvopastoril`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_silvopastoril)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 21
- **Extensión WGS84:** `[-63.69397, -22.196086, -59.141277, -16.589866]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_silvopastoril/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_silvopastoril) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_silvopastoril`).
[^metadata]: Metadatos de ppbr:SILVOPASTORIL en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_silvopastoril/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_silvopastoril/datapackage.json`).
