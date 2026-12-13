---
type: "Dataset"
title: "Isotermas del Municipio de Camiri - PTDI"
description: "El mapa presenta los valores de temperatura en el municipio de Camiri, representados mediante líneas isotermas, en base al PTDI 2021 - 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_isotermas_del_municipio_de_camiri_ptdi_2pu92"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_isotermas_del_municipio_de_camiri_ptdi_2pu92)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isotermas_del_municipio_de_camiri_ptdi_2pu92/metadata.json"
    title: "Metadatos de infospie:layer_isotermas_del_municipio_de_camiri__ptdi_2pu92 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isotermas_del_municipio_de_camiri_ptdi_2pu92/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Isotermas del Municipio de Camiri - PTDI"
    alt_label:
      - "infospie:layer_isotermas_del_municipio_de_camiri__ptdi_2pu92"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_isotermas_del_municipio_de_camiri_ptdi_2pu92"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_isotermas_del_municipio_de_camiri_ptdi_2pu92/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16334
      sha256: "ea2bd0a3b6fa5cbf0b4837ca04f779a6f61687aa6ebea7ae91ccad841a097877"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_isotermas_del_municipio_de_camiri_ptdi_2pu92/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 34290
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_isotermas_del_municipio_de_camiri_ptdi_2pu92/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28892
      sha256: "7b904e977507df380117ebd688bbf0859932a1a9e383b7fcd8820f34bdf840b6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isotermas_del_municipio_de_camiri_ptdi_2pu92/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isotermas_del_municipio_de_camiri_ptdi_2pu92/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isotermas_del_municipio_de_camiri_ptdi_2pu92/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.653991, -20.16619, -63.296071, -19.866765]
---

# Isotermas del Municipio de Camiri - PTDI

El mapa presenta los valores de temperatura en el municipio de Camiri, representados mediante líneas isotermas, en base al PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_isotermas_del_municipio_de_camiri__ptdi_2pu92`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_isotermas_del_municipio_de_camiri_ptdi_2pu92`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_isotermas_del_municipio_de_camiri_ptdi_2pu92)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-63.653991, -20.16619, -63.296071, -19.866765]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isotermas_del_municipio_de_camiri_ptdi_2pu92/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_isotermas_del_municipio_de_camiri_ptdi_2pu92) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_isotermas_del_municipio_de_camiri_ptdi_2pu92`).
[^metadata]: Metadatos de infospie:layer_isotermas_del_municipio_de_camiri__ptdi_2pu92 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isotermas_del_municipio_de_camiri_ptdi_2pu92/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isotermas_del_municipio_de_camiri_ptdi_2pu92/datapackage.json`).
