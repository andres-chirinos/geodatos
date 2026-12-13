---
type: "Dataset"
title: "Caminos_Vecinales"
description: "Capa vectorial bolivia:Caminos_Vecinales de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_caminos_vecinales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_caminos_vecinales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_caminos_vecinales/metadata.json"
    title: "Metadatos de bolivia:Caminos_Vecinales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_caminos_vecinales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Caminos_Vecinales"
    alt_label:
      - "bolivia:Caminos_Vecinales"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_caminos_vecinales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_caminos_vecinales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2886115
      sha256: "ec1edf20ad807865c0f8c942a47fa89894d699ec6a268fd3cdc2bb2e4f14399d"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_caminos_vecinales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10513751
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_caminos_vecinales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1430540
      sha256: "ed4d0eb717f1a6bce0653749cdb12a76fd762a6336e04c2912d9b14683bd6e72"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_caminos_vecinales/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_caminos_vecinales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_caminos_vecinales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.622307, -22.900728, -57.464722, -9.937375]
---

# Caminos_Vecinales

Capa vectorial bolivia:Caminos_Vecinales de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:Caminos_Vecinales`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_caminos_vecinales`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_caminos_vecinales)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 626
- **Extensión WGS84:** `[-69.622307, -22.900728, -57.464722, -9.937375]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_caminos_vecinales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_caminos_vecinales) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_caminos_vecinales`).
[^metadata]: Metadatos de bolivia:Caminos_Vecinales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_caminos_vecinales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_caminos_vecinales/datapackage.json`).
