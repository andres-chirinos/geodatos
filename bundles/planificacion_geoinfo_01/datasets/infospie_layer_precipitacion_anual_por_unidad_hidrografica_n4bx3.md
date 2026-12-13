---
type: "Dataset"
title: "Precipitación Anual por Unidad Hidrográfica"
description: "El mapa presenta la precipitación anual por unidad hidrográfica como un indicador clave para comprender la distribución del agua dentro del país."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_precipitacion_anual_por_unidad_hid_29b0e4fb475a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_precipitacion_anual_por_unidad_hid_29b0e4fb475a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_precipitacion_anual_por_unidad_hidrografica_n4bx3/metadata.json"
    title: "Metadatos de infospie:layer_precipitacion_anual_por_unidad_hidrografica_n4bx3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_precipitacion_anual_por_unidad_hidrografica_n4bx3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Precipitación Anual por Unidad Hidrográfica"
    alt_label:
      - "infospie:layer_precipitacion_anual_por_unidad_hidrografica_n4bx3"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_precipitacion_anual_por_unidad_hid_29b0e4fb475a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_precipitacion_anual_por_unidad_hid_29b0e4fb475a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18532929
      sha256: "9b5c9f43683c7ab386c19ce01d7435747e2f422971894f798e8a11c9cca8c528"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_precipitacion_anual_por_unidad_hid_29b0e4fb475a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 58442240
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_precipitacion_anual_por_unidad_hid_29b0e4fb475a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2382521
      sha256: "ebdbf812a2ed8836cacbffc7147bda8eb9780fb8755adb7f18ceca05a38efca5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_precipitacion_anual_por_unidad_hidrografica_n4bx3/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_precipitacion_anual_por_unidad_hidrografica_n4bx3/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_precipitacion_anual_por_unidad_hidrografica_n4bx3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.906219, -57.454433, -9.669631]
---

# Precipitación Anual por Unidad Hidrográfica

El mapa presenta la precipitación anual por unidad hidrográfica como un indicador clave para comprender la distribución del agua dentro del país.

## Ficha técnica

- **Capa original:** `infospie:layer_precipitacion_anual_por_unidad_hidrografica_n4bx3`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_precipitacion_anual_por_unidad_hid_29b0e4fb475a`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_precipitacion_anual_por_unidad_hid_29b0e4fb475a)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 65
- **Extensión WGS84:** `[-69.644412, -22.906219, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_precipitacion_anual_por_unidad_hidrografica_n4bx3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_precipitacion_anual_por_unidad_hid_29b0e4fb475a) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_precipitacion_anual_por_unidad_hid_29b0e4fb475a`).
[^metadata]: Metadatos de infospie:layer_precipitacion_anual_por_unidad_hidrografica_n4bx3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_precipitacion_anual_por_unidad_hidrografica_n4bx3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_precipitacion_anual_por_unidad_hidrografica_n4bx3/datapackage.json`).
