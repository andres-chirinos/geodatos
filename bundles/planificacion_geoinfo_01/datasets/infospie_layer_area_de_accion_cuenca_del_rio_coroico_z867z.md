---
type: "Dataset"
title: "Área de acción (Cuenca del Río Coroico)"
description: "El mapa presenta una descripción del area de acción según la Cuenca del Río Coroico, para la propuesta de zonificación agroecológica de la cuenca."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_area_de_accion_cuenca_del_rio_coroico_z867z"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_area_de_accion_cuenca_del_rio_coroico_z867z)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_area_de_accion_cuenca_del_rio_coroico_z867z/metadata.json"
    title: "Metadatos de infospie:layer_area_de_accion_cuenca_del_rio_coroico_z867z en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_area_de_accion_cuenca_del_rio_coroico_z867z/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área de acción (Cuenca del Río Coroico)"
    alt_label:
      - "infospie:layer_area_de_accion_cuenca_del_rio_coroico_z867z"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_area_de_accion_cuenca_del_rio_coroico_z867z"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_area_de_accion_cuenca_del_rio_coroico_z867z/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 247209
      sha256: "d6b4cdc75c31e40b5cede8f2d00f706c3c04e15af3778cc9718687f828c22a72"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_area_de_accion_cuenca_del_rio_coroico_z867z/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 698720
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_area_de_accion_cuenca_del_rio_coroico_z867z/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 89714
      sha256: "a2ec7ac01b4ee149cf8aa9b780d479fb3311f79b933f4733f912205ac2de9aad"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_area_de_accion_cuenca_del_rio_coroico_z867z/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_area_de_accion_cuenca_del_rio_coroico_z867z/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_area_de_accion_cuenca_del_rio_coroico_z867z/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.5382, -16.420677, -67.226737, -15.099456]
---

# Área de acción (Cuenca del Río Coroico)

El mapa presenta una descripción del area de acción según la Cuenca del Río Coroico, para la propuesta de zonificación agroecológica de la cuenca.

## Ficha técnica

- **Capa original:** `infospie:layer_area_de_accion_cuenca_del_rio_coroico_z867z`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_area_de_accion_cuenca_del_rio_coroico_z867z`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_area_de_accion_cuenca_del_rio_coroico_z867z)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19
- **Extensión WGS84:** `[-68.5382, -16.420677, -67.226737, -15.099456]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_area_de_accion_cuenca_del_rio_coroico_z867z/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_area_de_accion_cuenca_del_rio_coroico_z867z) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_area_de_accion_cuenca_del_rio_coroico_z867z`).
[^metadata]: Metadatos de infospie:layer_area_de_accion_cuenca_del_rio_coroico_z867z en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_area_de_accion_cuenca_del_rio_coroico_z867z/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_area_de_accion_cuenca_del_rio_coroico_z867z/datapackage.json`).
