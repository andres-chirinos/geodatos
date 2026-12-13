---
type: "Dataset"
title: "AGROINDUSTRIAL_Y_EXPORTACION"
description: "Capa vectorial ppbr:AGROINDUSTRIAL_Y_EXPORTACION de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_agroindustrial_y_exportacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_agroindustrial_y_exportacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_agroindustrial_y_exportacion/metadata.json"
    title: "Metadatos de ppbr:AGROINDUSTRIAL_Y_EXPORTACION en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_agroindustrial_y_exportacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "AGROINDUSTRIAL_Y_EXPORTACION"
    alt_label:
      - "ppbr:AGROINDUSTRIAL_Y_EXPORTACION"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_agroindustrial_y_exportacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_agroindustrial_y_exportacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4590865
      sha256: "980b217311ef854486647bd2cd89f3878880e1a52840c8ea77b4c8b1925649e3"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_agroindustrial_y_exportacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10815319
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_agroindustrial_y_exportacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 625004
      sha256: "494df0d8fa4a88d3275fee457759c9f2aa38e63df0a3d9eb4ca55c9dfe9b664c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_agroindustrial_y_exportacion/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_agroindustrial_y_exportacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_agroindustrial_y_exportacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.864107, -18.604963, -60.232391, -16.036819]
---

# AGROINDUSTRIAL_Y_EXPORTACION

Capa vectorial ppbr:AGROINDUSTRIAL_Y_EXPORTACION de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:AGROINDUSTRIAL_Y_EXPORTACION`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_agroindustrial_y_exportacion`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_agroindustrial_y_exportacion)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 25
- **Extensión WGS84:** `[-65.864107, -18.604963, -60.232391, -16.036819]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_agroindustrial_y_exportacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_agroindustrial_y_exportacion) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_agroindustrial_y_exportacion`).
[^metadata]: Metadatos de ppbr:AGROINDUSTRIAL_Y_EXPORTACION en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_agroindustrial_y_exportacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_agroindustrial_y_exportacion/datapackage.json`).
