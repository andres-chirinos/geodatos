---
type: "Dataset"
title: "Vegetación del Municipio de Camiri - PTDI"
description: "El mapa describe la cobertura de vegetación y áreas protegidas en el municipio de Camiri, según el PTDI 2021 - 2025."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vegetacion_del_municipio_de_camiri_ptdi_2xy0d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vegetacion_del_municipio_de_camiri_ptdi_2xy0d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vegetacion_del_municipio_de_camiri_ptdi_2xy0d/metadata.json"
    title: "Metadatos de infospie:layer_vegetacion_del_municipio_de_camiri__ptdi_2xy0d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vegetacion_del_municipio_de_camiri_ptdi_2xy0d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vegetación del Municipio de Camiri - PTDI"
    alt_label:
      - "infospie:layer_vegetacion_del_municipio_de_camiri__ptdi_2xy0d"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_vegetacion_del_municipio_de_camiri_ptdi_2xy0d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vegetacion_del_municipio_de_camiri_ptdi_2xy0d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 51385
      sha256: "fbf10432cf7224e1e299f89fb17cad2b1962a44f957d38407381194af5f3b17f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vegetacion_del_municipio_de_camiri_ptdi_2xy0d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 182196
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vegetacion_del_municipio_de_camiri_ptdi_2xy0d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 85425
      sha256: "ca8eee87b7f381d5083db153f75b26cc644cf5afc12e5c352106a3ea4e3bd1bc"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vegetacion_del_municipio_de_camiri_ptdi_2xy0d/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vegetacion_del_municipio_de_camiri_ptdi_2xy0d/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vegetacion_del_municipio_de_camiri_ptdi_2xy0d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.698162, -20.241786, -63.2929, -19.860009]
---

# Vegetación del Municipio de Camiri - PTDI

El mapa describe la cobertura de vegetación y áreas protegidas en el municipio de Camiri, según el PTDI 2021 - 2025.

## Ficha técnica

- **Capa original:** `infospie:layer_vegetacion_del_municipio_de_camiri__ptdi_2xy0d`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_vegetacion_del_municipio_de_camiri_ptdi_2xy0d`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vegetacion_del_municipio_de_camiri_ptdi_2xy0d)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 55
- **Extensión WGS84:** `[-63.698162, -20.241786, -63.2929, -19.860009]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vegetacion_del_municipio_de_camiri_ptdi_2xy0d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vegetacion_del_municipio_de_camiri_ptdi_2xy0d) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vegetacion_del_municipio_de_camiri_ptdi_2xy0d`).
[^metadata]: Metadatos de infospie:layer_vegetacion_del_municipio_de_camiri__ptdi_2xy0d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vegetacion_del_municipio_de_camiri_ptdi_2xy0d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vegetacion_del_municipio_de_camiri_ptdi_2xy0d/datapackage.json`).
