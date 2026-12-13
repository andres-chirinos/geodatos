---
type: "Dataset"
title: "Deforestación 2021"
description: "El mapa presenta la superficie en hectáreas (ha) de deforestación en el año 2021, con el fin de realizar un seguimiento y monitoreo de la pérdida de bosque en el territorio nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2021_15awif"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2021_15awif)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2021_15awif/metadata.json"
    title: "Metadatos de infospie:layer_deforestacion_2021_15awif en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2021_15awif/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Deforestación 2021"
    alt_label:
      - "infospie:layer_deforestacion_2021_15awif"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2021_15awif"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2021_15awif/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14387641
      sha256: "746202c72476f9f0dbc9d717ce1b4894a286ece6a2799c1723562c793705132b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2021_15awif/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 189476102
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2021_15awif/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 14131133
      sha256: "5d45e5a3f0fdb92d06d5552fd8272044eca70f9933c0e71a1e22303e12cd3fc7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2021_15awif/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2021_15awif/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2021_15awif/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.560864, -22.875509, -57.524428, -9.788313]
---

# Deforestación 2021

El mapa presenta la superficie en hectáreas (ha) de deforestación en el año 2021, con el fin de realizar un seguimiento y monitoreo de la pérdida de bosque en el territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_deforestacion_2021_15awif`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2021_15awif`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2021_15awif)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 272691
- **Extensión WGS84:** `[-69.560864, -22.875509, -57.524428, -9.788313]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2021_15awif/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2021_15awif) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2021_15awif`).
[^metadata]: Metadatos de infospie:layer_deforestacion_2021_15awif en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2021_15awif/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2021_15awif/datapackage.json`).
