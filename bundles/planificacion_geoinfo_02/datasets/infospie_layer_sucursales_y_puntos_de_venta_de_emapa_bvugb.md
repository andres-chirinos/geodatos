---
type: "Dataset"
title: "Sucursales y Puntos de Venta de EMAPA"
description: "EL mapa muestra la ubicación de las sucursales y lugares de venta de productos en EMAPA a nivel nacional"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_sucursales_y_puntos_de_venta_de_emapa_bvugb"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_sucursales_y_puntos_de_venta_de_emapa_bvugb)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sucursales_y_puntos_de_venta_de_emapa_bvugb/metadata.json"
    title: "Metadatos de infospie:layer_sucursales_y_puntos_de_venta__de_emapa_bvugb en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sucursales_y_puntos_de_venta_de_emapa_bvugb/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sucursales y Puntos de Venta de EMAPA"
    alt_label:
      - "infospie:layer_sucursales_y_puntos_de_venta__de_emapa_bvugb"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_sucursales_y_puntos_de_venta_de_emapa_bvugb"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_sucursales_y_puntos_de_venta_de_emapa_bvugb/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11170
      sha256: "1f229c97ad730c35d66ed26f4a7ff27d896aed52bda306a5a43c79bfb00dc02a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_sucursales_y_puntos_de_venta_de_emapa_bvugb/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 30974
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_sucursales_y_puntos_de_venta_de_emapa_bvugb/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21792
      sha256: "d4f6907dc34e38d129327e10cb73d6aaccf47a0ca54302fc05a4e73f3cba23fd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sucursales_y_puntos_de_venta_de_emapa_bvugb/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sucursales_y_puntos_de_venta_de_emapa_bvugb/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sucursales_y_puntos_de_venta_de_emapa_bvugb/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.129699, -22.016913, -59.751174, -11.003141]
---

# Sucursales y Puntos de Venta de EMAPA

EL mapa muestra la ubicación de las sucursales y lugares de venta de productos en EMAPA a nivel nacional

## Ficha técnica

- **Capa original:** `infospie:layer_sucursales_y_puntos_de_venta__de_emapa_bvugb`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_sucursales_y_puntos_de_venta_de_emapa_bvugb`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_sucursales_y_puntos_de_venta_de_emapa_bvugb)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 78
- **Extensión WGS84:** `[-69.129699, -22.016913, -59.751174, -11.003141]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sucursales_y_puntos_de_venta_de_emapa_bvugb/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_sucursales_y_puntos_de_venta_de_emapa_bvugb) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_sucursales_y_puntos_de_venta_de_emapa_bvugb`).
[^metadata]: Metadatos de infospie:layer_sucursales_y_puntos_de_venta__de_emapa_bvugb en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sucursales_y_puntos_de_venta_de_emapa_bvugb/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sucursales_y_puntos_de_venta_de_emapa_bvugb/datapackage.json`).
