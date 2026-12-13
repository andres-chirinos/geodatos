---
type: "Dataset"
title: "Apeaderos del Tren Metropolitano en el Departamento de Cochabamba"
description: "El mapa muestra todas las estaciones o apeaderos ferroviarios que facilitan el acceso de los pasajeros a los trenes, así como su descenso, conectados a las diferentes líneas del tren cochabambino."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_apeaderos_del_tren_metropolitano_e_f8ea96954d28"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_apeaderos_del_tren_metropolitano_e_f8ea96954d28)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_apeaderos_del_tren_metropolitano_en_el_departamen_alqlq/metadata.json"
    title: "Metadatos de infospie:layer_apeaderos_del_tren_metropolitano_en_el_departamen_alqlq en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_apeaderos_del_tren_metropolitano_en_el_departamen_alqlq/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Apeaderos del Tren Metropolitano en el Departamento de Cochabamba"
    alt_label:
      - "infospie:layer_apeaderos_del_tren_metropolitano_en_el_departamen_alqlq"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_apeaderos_del_tren_metropolitano_e_f8ea96954d28"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_apeaderos_del_tren_metropolitano_e_f8ea96954d28/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4998
      sha256: "dcde914fb780c90fdce3559315065606db09734f261dedbb8e716a2a02118297"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_apeaderos_del_tren_metropolitano_e_f8ea96954d28/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11856
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_apeaderos_del_tren_metropolitano_e_f8ea96954d28/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22265
      sha256: "36321fccd95476e458c240bb7093e68c8fcbc29536cd1e149926b914f0397b7f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_apeaderos_del_tren_metropolitano_en_el_departamen_alqlq/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_apeaderos_del_tren_metropolitano_en_el_departamen_alqlq/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_apeaderos_del_tren_metropolitano_en_el_departamen_alqlq/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.331492, -17.473113, -66.118479, -17.398642]
---

# Apeaderos del Tren Metropolitano en el Departamento de Cochabamba

El mapa muestra todas las estaciones o apeaderos ferroviarios que facilitan el acceso de los pasajeros a los trenes, así como su descenso, conectados a las diferentes líneas del tren cochabambino.

## Ficha técnica

- **Capa original:** `infospie:layer_apeaderos_del_tren_metropolitano_en_el_departamen_alqlq`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_apeaderos_del_tren_metropolitano_e_f8ea96954d28`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_apeaderos_del_tren_metropolitano_e_f8ea96954d28)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 34
- **Extensión WGS84:** `[-66.331492, -17.473113, -66.118479, -17.398642]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_apeaderos_del_tren_metropolitano_en_el_departamen_alqlq/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_apeaderos_del_tren_metropolitano_e_f8ea96954d28) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_apeaderos_del_tren_metropolitano_e_f8ea96954d28`).
[^metadata]: Metadatos de infospie:layer_apeaderos_del_tren_metropolitano_en_el_departamen_alqlq en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_apeaderos_del_tren_metropolitano_en_el_departamen_alqlq/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_apeaderos_del_tren_metropolitano_en_el_departamen_alqlq/datapackage.json`).
