---
type: "Dataset"
title: "Áreas Protegidas Departamentales"
description: "El mapa presenta la ubicación de áreas protegidas a nivel departamental."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegidas_departamentales_hdhj1j"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegidas_departamentales_hdhj1j)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegidas_departamentales_hdhj1j/metadata.json"
    title: "Metadatos de infospie:layer_areas_protegidas_departamentales_hdhj1j en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegidas_departamentales_hdhj1j/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas Protegidas Departamentales"
    alt_label:
      - "infospie:layer_areas_protegidas_departamentales_hdhj1j"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegidas_departamentales_hdhj1j"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegidas_departamentales_hdhj1j/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 405169
      sha256: "889ee1b006f1556c53b3a03c177a62a86baec378d61ad9abde024bd1b6537613"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegidas_departamentales_hdhj1j/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1187495
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegidas_departamentales_hdhj1j/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 72026
      sha256: "d9a3226f72db27f67177c9397e37d73f76c862bdef9fcc579dec76705be1864d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegidas_departamentales_hdhj1j/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegidas_departamentales_hdhj1j/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegidas_departamentales_hdhj1j/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.536636, -21.898384, -58.959633, -9.667979]
---

# Áreas Protegidas Departamentales

El mapa presenta la  ubicación  de áreas protegidas a nivel departamental.

## Ficha técnica

- **Capa original:** `infospie:layer_areas_protegidas_departamentales_hdhj1j`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegidas_departamentales_hdhj1j`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegidas_departamentales_hdhj1j)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 71
- **Extensión WGS84:** `[-68.536636, -21.898384, -58.959633, -9.667979]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegidas_departamentales_hdhj1j/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegidas_departamentales_hdhj1j) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegidas_departamentales_hdhj1j`).
[^metadata]: Metadatos de infospie:layer_areas_protegidas_departamentales_hdhj1j en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegidas_departamentales_hdhj1j/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegidas_departamentales_hdhj1j/datapackage.json`).
