---
type: "Dataset"
title: "TURISTICO_ESCENICO"
description: "Capa vectorial ppbr:TURISTICO_ESCENICO de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_turistico_escenico"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_turistico_escenico)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_turistico_escenico/metadata.json"
    title: "Metadatos de ppbr:TURISTICO_ESCENICO en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_turistico_escenico/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "TURISTICO_ESCENICO"
    alt_label:
      - "ppbr:TURISTICO_ESCENICO"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_turistico_escenico"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_turistico_escenico/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15726800
      sha256: "177f6086b17c17946b99aa3ea1f8bf96d587ebbe0af8f8d995743e97888de4b0"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_turistico_escenico/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 38783411
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_turistico_escenico/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2502577
      sha256: "34c514e1cd3271c227b4ac12b1a77f5cd977df4dc63c34873744140aa9380eb5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_turistico_escenico/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_turistico_escenico/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_turistico_escenico/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.518822, -22.901023, -58.735417, -12.006816]
---

# TURISTICO_ESCENICO

Capa vectorial ppbr:TURISTICO_ESCENICO de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:TURISTICO_ESCENICO`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_turistico_escenico`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_turistico_escenico)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 205
- **Extensión WGS84:** `[-69.518822, -22.901023, -58.735417, -12.006816]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_turistico_escenico/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_turistico_escenico) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_turistico_escenico`).
[^metadata]: Metadatos de ppbr:TURISTICO_ESCENICO en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_turistico_escenico/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_turistico_escenico/datapackage.json`).
