---
type: "Dataset"
title: "Exposición al cambio climático en la Cuenca Coroico"
description: "El mapa muestra la Exposición al cambio climático. El mapa de “Exposición en la Cuenca del Río Coroico” revela cómo diversas áreas se ven afectadas por el cambio climático, utilizando una escala cromática que va del verde (muy baja) al rojo (muy alta). Esto facilita una comprensión clara de las áre…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_exposicion_al_cambio_climatico_en_99d7f360e908"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_exposicion_al_cambio_climatico_en_99d7f360e908)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_exposicion_al_cambio_climatico_en_la_cuenca_coroi_i69d2/metadata.json"
    title: "Metadatos de infospie:layer_exposicion_al_cambio_climatico_en_la_cuenca_coroi_i69d2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_exposicion_al_cambio_climatico_en_la_cuenca_coroi_i69d2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Exposición al cambio climático en la Cuenca Coroico"
    alt_label:
      - "infospie:layer_exposicion_al_cambio_climatico_en_la_cuenca_coroi_i69d2"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_exposicion_al_cambio_climatico_en_99d7f360e908"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_exposicion_al_cambio_climatico_en_99d7f360e908/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 214322
      sha256: "bb64e9564bfde1e4c3bae91cd9630492c6744fb127e66eb7ac08fc563f23e711"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_exposicion_al_cambio_climatico_en_99d7f360e908/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 730811
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_exposicion_al_cambio_climatico_en_99d7f360e908/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 114878
      sha256: "f4e79e9ab674e9a16360e6474c8cf744078e76784f17bb10ed8a4f23f1f7548e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_exposicion_al_cambio_climatico_en_la_cuenca_coroi_i69d2/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_exposicion_al_cambio_climatico_en_la_cuenca_coroi_i69d2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_exposicion_al_cambio_climatico_en_la_cuenca_coroi_i69d2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.538229, -16.413134, -67.227433, -15.102888]
---

# Exposición al cambio climático en la Cuenca Coroico

El mapa muestra  la Exposición al cambio climático. El mapa de “Exposición en la Cuenca del Río Coroico” revela cómo diversas áreas se ven 
afectadas por el cambio climático, utilizando una escala cromática que va del verde (muy baja) al rojo (muy alta). Esto facilita una comprensión clara de las áreas más afectadas.
La tabla complementa el mapa al proporcionar datos numéricos sobre el índice de exposición en cada municipio y en la cuenca en general. Se divide en cinco categorías: Muy Baja, Baja, Media, Alta y Muy Alta.

## Ficha técnica

- **Capa original:** `infospie:layer_exposicion_al_cambio_climatico_en_la_cuenca_coroi_i69d2`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_exposicion_al_cambio_climatico_en_99d7f360e908`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_exposicion_al_cambio_climatico_en_99d7f360e908)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 70
- **Extensión WGS84:** `[-68.538229, -16.413134, -67.227433, -15.102888]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_exposicion_al_cambio_climatico_en_la_cuenca_coroi_i69d2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_exposicion_al_cambio_climatico_en_99d7f360e908) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_exposicion_al_cambio_climatico_en_99d7f360e908`).
[^metadata]: Metadatos de infospie:layer_exposicion_al_cambio_climatico_en_la_cuenca_coroi_i69d2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_exposicion_al_cambio_climatico_en_la_cuenca_coroi_i69d2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_exposicion_al_cambio_climatico_en_la_cuenca_coroi_i69d2/datapackage.json`).
