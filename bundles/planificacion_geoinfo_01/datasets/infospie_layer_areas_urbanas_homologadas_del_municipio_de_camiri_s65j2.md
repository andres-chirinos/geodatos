---
type: "Dataset"
title: "Áreas Urbanas Homologadas del Municipio de Camiri - PTDI"
description: "El mapa muestra las áreas urbanas homologadas en el municipio de Camiri, según el PTDI 2021 - 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_urbanas_homologadas_del_muni_5b1ef2f72eae"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_urbanas_homologadas_del_muni_5b1ef2f72eae)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_urbanas_homologadas_del_municipio_de_camiri_s65j2/metadata.json"
    title: "Metadatos de infospie:layer_areas_urbanas_homologadas_del_municipio_de_camiri_s65j2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_urbanas_homologadas_del_municipio_de_camiri_s65j2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas Urbanas Homologadas del Municipio de Camiri - PTDI"
    alt_label:
      - "infospie:layer_areas_urbanas_homologadas_del_municipio_de_camiri_s65j2"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_urbanas_homologadas_del_muni_5b1ef2f72eae"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_urbanas_homologadas_del_muni_5b1ef2f72eae/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 28641
      sha256: "230cd7ed8e440562072bf36c1d537e40074f33b5eaa69a79cd37d4d93fe196d1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_urbanas_homologadas_del_muni_5b1ef2f72eae/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 110349
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_urbanas_homologadas_del_muni_5b1ef2f72eae/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 44470
      sha256: "01d282cf02cb7e485dcd3d3c7852d7768d32803334a3383ecdacb650f94811a6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_urbanas_homologadas_del_municipio_de_camiri_s65j2/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_urbanas_homologadas_del_municipio_de_camiri_s65j2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_urbanas_homologadas_del_municipio_de_camiri_s65j2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.544551, -20.070113, -63.502153, -19.991354]
---

# Áreas Urbanas Homologadas del Municipio de Camiri - PTDI

El mapa muestra las áreas urbanas homologadas en el municipio de Camiri, según el PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_areas_urbanas_homologadas_del_municipio_de_camiri_s65j2`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_urbanas_homologadas_del_muni_5b1ef2f72eae`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_urbanas_homologadas_del_muni_5b1ef2f72eae)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 59
- **Extensión WGS84:** `[-63.544551, -20.070113, -63.502153, -19.991354]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_urbanas_homologadas_del_municipio_de_camiri_s65j2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_urbanas_homologadas_del_muni_5b1ef2f72eae) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_urbanas_homologadas_del_muni_5b1ef2f72eae`).
[^metadata]: Metadatos de infospie:layer_areas_urbanas_homologadas_del_municipio_de_camiri_s65j2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_urbanas_homologadas_del_municipio_de_camiri_s65j2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_urbanas_homologadas_del_municipio_de_camiri_s65j2/datapackage.json`).
