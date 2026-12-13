---
type: "Dataset"
title: "Centro de Silos del Municipio de Montero - PTDI"
description: "El mapa muestra los tipos de centros de cilos en el municipio de Montero, según el PTDI 2021 - 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centro_de_silos_del_municipio_de_m_5dd3aa59c92e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_centro_de_silos_del_municipio_de_m_5dd3aa59c92e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centro_de_silos_del_municipio_de_montero_ptdi_rckex/metadata.json"
    title: "Metadatos de infospie:layer_centro_de_silos_del_municipio_de_montero__ptdi_rckex en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centro_de_silos_del_municipio_de_montero_ptdi_rckex/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centro de Silos del Municipio de Montero - PTDI"
    alt_label:
      - "infospie:layer_centro_de_silos_del_municipio_de_montero__ptdi_rckex"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_centro_de_silos_del_municipio_de_m_5dd3aa59c92e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centro_de_silos_del_municipio_de_m_5dd3aa59c92e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5118
      sha256: "47d525b26f2526978ee684502fd1dbc8148bcccbfae6a7945166725a3510e40e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centro_de_silos_del_municipio_de_m_5dd3aa59c92e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7019
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centro_de_silos_del_municipio_de_m_5dd3aa59c92e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18307
      sha256: "0166df007da1cf73e3f26d81b2bd1a814194b0735e7d459f411b089e40c7cde6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centro_de_silos_del_municipio_de_montero_ptdi_rckex/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centro_de_silos_del_municipio_de_montero_ptdi_rckex/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centro_de_silos_del_municipio_de_montero_ptdi_rckex/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.2754, -17.348379, -63.249033, -17.316969]
---

# Centro de Silos del Municipio de Montero - PTDI

El mapa muestra los tipos de centros de cilos en el municipio de Montero, según el PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_centro_de_silos_del_municipio_de_montero__ptdi_rckex`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_centro_de_silos_del_municipio_de_m_5dd3aa59c92e`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centro_de_silos_del_municipio_de_m_5dd3aa59c92e)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 15
- **Extensión WGS84:** `[-63.2754, -17.348379, -63.249033, -17.316969]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centro_de_silos_del_municipio_de_montero_ptdi_rckex/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_centro_de_silos_del_municipio_de_m_5dd3aa59c92e) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centro_de_silos_del_municipio_de_m_5dd3aa59c92e`).
[^metadata]: Metadatos de infospie:layer_centro_de_silos_del_municipio_de_montero__ptdi_rckex en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centro_de_silos_del_municipio_de_montero_ptdi_rckex/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centro_de_silos_del_municipio_de_montero_ptdi_rckex/datapackage.json`).
