---
type: "Dataset"
title: "Textura (Cuenca del Río Coroico)"
description: "El mapa de Textura de suelos de la cuenca del río Coroico, en su reclasificación se tiene los suelos Franco arcilloso arenoso, Franco arcilloso y Franco para la propuesta de zonificación agroecológica de la cuenca."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_textura_cuenca_del_rio_coroico_2of4y"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_textura_cuenca_del_rio_coroico_2of4y)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_textura_cuenca_del_rio_coroico_2of4y/metadata.json"
    title: "Metadatos de infospie:layer_textura_cuenca_del_rio_coroico_2of4y en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_textura_cuenca_del_rio_coroico_2of4y/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Textura (Cuenca del Río Coroico)"
    alt_label:
      - "infospie:layer_textura_cuenca_del_rio_coroico_2of4y"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_textura_cuenca_del_rio_coroico_2of4y"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_textura_cuenca_del_rio_coroico_2of4y/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1223977
      sha256: "93e92f10e1a70b173d2bb3fbf3f36bd5ae9eeba7909a1f74e556009bcc0de221"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_textura_cuenca_del_rio_coroico_2of4y/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4453511
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_textura_cuenca_del_rio_coroico_2of4y/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 542725
      sha256: "ef5798dd9e32b225245f55466c4d2490796c9b664767634c9220eea96bd88e98"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_textura_cuenca_del_rio_coroico_2of4y/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_textura_cuenca_del_rio_coroico_2of4y/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_textura_cuenca_del_rio_coroico_2of4y/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.538674, -16.420701, -67.22695, -15.098903]
---

# Textura (Cuenca del Río Coroico)

El mapa de Textura de suelos de la cuenca del río Coroico, en su reclasificación se tiene los suelos Franco arcilloso arenoso, Franco arcilloso y Franco para la propuesta de zonificación agroecológica de la cuenca.

## Ficha técnica

- **Capa original:** `infospie:layer_textura_cuenca_del_rio_coroico_2of4y`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_textura_cuenca_del_rio_coroico_2of4y`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_textura_cuenca_del_rio_coroico_2of4y)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1915
- **Extensión WGS84:** `[-68.538674, -16.420701, -67.22695, -15.098903]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_textura_cuenca_del_rio_coroico_2of4y/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_textura_cuenca_del_rio_coroico_2of4y) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_textura_cuenca_del_rio_coroico_2of4y`).
[^metadata]: Metadatos de infospie:layer_textura_cuenca_del_rio_coroico_2of4y en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_textura_cuenca_del_rio_coroico_2of4y/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_textura_cuenca_del_rio_coroico_2of4y/datapackage.json`).
