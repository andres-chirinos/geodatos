---
type: "Dataset"
title: "CapitalesMunicipales"
description: "Capa vectorial bolivia:CapitalesMunicipales de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_capitalesmunicipales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_capitalesmunicipales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_capitalesmunicipales/metadata.json"
    title: "Metadatos de bolivia:CapitalesMunicipales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_capitalesmunicipales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CapitalesMunicipales"
    alt_label:
      - "bolivia:CapitalesMunicipales"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_capitalesmunicipales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_capitalesmunicipales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 36490
      sha256: "1d948d23887a2b9cf66fd9a68a11a9eb2299294ae9e57e86626ce07ce77752e7"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_capitalesmunicipales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 161139
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_capitalesmunicipales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 66795
      sha256: "2899b9b7a2d6acc86a8d3cae5c0681445540657e1691cb8240d560d3ac37474c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_capitalesmunicipales/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_capitalesmunicipales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_capitalesmunicipales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.567313, -22.733069, -57.716281, -10.0592]
---

# CapitalesMunicipales

Capa vectorial bolivia:CapitalesMunicipales de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:CapitalesMunicipales`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_capitalesmunicipales`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_capitalesmunicipales)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 339
- **Extensión WGS84:** `[-69.567313, -22.733069, -57.716281, -10.0592]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_capitalesmunicipales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_capitalesmunicipales) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_capitalesmunicipales`).
[^metadata]: Metadatos de bolivia:CapitalesMunicipales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_capitalesmunicipales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_capitalesmunicipales/datapackage.json`).
