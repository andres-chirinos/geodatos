---
type: "Dataset"
title: "SANTA_CRUZ_TRIGO_PRED_CULT"
description: "Capa vectorial bolivia:SANTA_CRUZ_TRIGO_PRED_CULT de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_santa_cruz_trigo_pred_cult"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_santa_cruz_trigo_pred_cult)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_santa_cruz_trigo_pred_cult/metadata.json"
    title: "Metadatos de bolivia:SANTA_CRUZ_TRIGO_PRED_CULT en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_santa_cruz_trigo_pred_cult/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "SANTA_CRUZ_TRIGO_PRED_CULT"
    alt_label:
      - "bolivia:SANTA_CRUZ_TRIGO_PRED_CULT"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_santa_cruz_trigo_pred_cult"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_santa_cruz_trigo_pred_cult/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17388618
      sha256: "d048dbf786920966296ee20b30e4fd9c746e460b69c17ce84b431214d7773c1a"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_santa_cruz_trigo_pred_cult/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 37729984
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_santa_cruz_trigo_pred_cult/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2394980
      sha256: "93fe920289570c02b8d3e69d0b68f822e900ef2103e809112bdf97e1f654819c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_santa_cruz_trigo_pred_cult/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_santa_cruz_trigo_pred_cult/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_santa_cruz_trigo_pred_cult/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.775412, -18.96146, -63.686605, -17.712284]
---

# SANTA_CRUZ_TRIGO_PRED_CULT

Capa vectorial bolivia:SANTA_CRUZ_TRIGO_PRED_CULT de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:SANTA_CRUZ_TRIGO_PRED_CULT`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_santa_cruz_trigo_pred_cult`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_santa_cruz_trigo_pred_cult)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 5668
- **Extensión WGS84:** `[-64.775412, -18.96146, -63.686605, -17.712284]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_santa_cruz_trigo_pred_cult/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_santa_cruz_trigo_pred_cult) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_santa_cruz_trigo_pred_cult`).
[^metadata]: Metadatos de bolivia:SANTA_CRUZ_TRIGO_PRED_CULT en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_santa_cruz_trigo_pred_cult/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_santa_cruz_trigo_pred_cult/datapackage.json`).
