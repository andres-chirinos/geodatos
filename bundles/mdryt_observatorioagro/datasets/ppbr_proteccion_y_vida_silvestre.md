---
type: "Dataset"
title: "PROTECCION_Y_VIDA_SILVESTRE"
description: "Capa vectorial ppbr:PROTECCION_Y_VIDA_SILVESTRE de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_proteccion_y_vida_silvestre"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_proteccion_y_vida_silvestre)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_proteccion_y_vida_silvestre/metadata.json"
    title: "Metadatos de ppbr:PROTECCION_Y_VIDA_SILVESTRE en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_proteccion_y_vida_silvestre/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "PROTECCION_Y_VIDA_SILVESTRE"
    alt_label:
      - "ppbr:PROTECCION_Y_VIDA_SILVESTRE"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_proteccion_y_vida_silvestre"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_proteccion_y_vida_silvestre/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10772441
      sha256: "674bf9f5c614d99cf37f44374cd5480545492c169461f994ab5c2a2ae1b5c29b"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_proteccion_y_vida_silvestre/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26295579
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_proteccion_y_vida_silvestre/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1592050
      sha256: "acbc5a0abfc9d4b3aaf07daa35a1fe3e14d61dc4d65b716f01ae14d66364992f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_proteccion_y_vida_silvestre/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_proteccion_y_vida_silvestre/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_proteccion_y_vida_silvestre/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.258238, -22.856289, -57.703354, -9.781937]
---

# PROTECCION_Y_VIDA_SILVESTRE

Capa vectorial ppbr:PROTECCION_Y_VIDA_SILVESTRE de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:PROTECCION_Y_VIDA_SILVESTRE`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_proteccion_y_vida_silvestre`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_proteccion_y_vida_silvestre)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 56
- **Extensión WGS84:** `[-69.258238, -22.856289, -57.703354, -9.781937]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_proteccion_y_vida_silvestre/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_proteccion_y_vida_silvestre) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_proteccion_y_vida_silvestre`).
[^metadata]: Metadatos de ppbr:PROTECCION_Y_VIDA_SILVESTRE en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_proteccion_y_vida_silvestre/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_proteccion_y_vida_silvestre/datapackage.json`).
