---
type: "Dataset"
title: "SANTA_CRUZ_MAIZ"
description: "Capa vectorial bolivia:SANTA_CRUZ_MAIZ de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_santa_cruz_maiz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_santa_cruz_maiz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_santa_cruz_maiz/metadata.json"
    title: "Metadatos de bolivia:SANTA_CRUZ_MAIZ en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_santa_cruz_maiz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "SANTA_CRUZ_MAIZ"
    alt_label:
      - "bolivia:SANTA_CRUZ_MAIZ"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_santa_cruz_maiz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_santa_cruz_maiz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 32791942
      sha256: "2d2ddc4b9ec79106385889e2c44b5bc609aded5b32df9e9ecb6e7873d9a780ee"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_santa_cruz_maiz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 111959153
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_santa_cruz_maiz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 7780131
      sha256: "1ac9d6acbdc6a42223c06fabe747f127d93e784eb1c1a6d0dfb4ae0dde725923"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_santa_cruz_maiz/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_santa_cruz_maiz/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_santa_cruz_maiz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.757842, -20.260333, -59.394271, -15.819242]
---

# SANTA_CRUZ_MAIZ

Capa vectorial bolivia:SANTA_CRUZ_MAIZ de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:SANTA_CRUZ_MAIZ`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_santa_cruz_maiz`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_santa_cruz_maiz)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 10200
- **Extensión WGS84:** `[-64.757842, -20.260333, -59.394271, -15.819242]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_santa_cruz_maiz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_santa_cruz_maiz) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_santa_cruz_maiz`).
[^metadata]: Metadatos de bolivia:SANTA_CRUZ_MAIZ en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_santa_cruz_maiz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_santa_cruz_maiz/datapackage.json`).
