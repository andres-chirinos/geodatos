---
type: "Dataset"
title: "Organizaciones Territoriales de Base en el municipio de Cochabamba - PTDI"
description: "El mapa muestra las Organizaciones Territoriales de Base - OTB en el Municipio de Cochabamba, según el PTDI 2021 - 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_organizaciones_territoriales_de_ba_150db1d134e4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_organizaciones_territoriales_de_ba_150db1d134e4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_organizaciones_territoriales_de_base_en_el_munici_o9ggg/metadata.json"
    title: "Metadatos de infospie:layer_organizaciones_territoriales_de_base_en_el_munici_o9ggg en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_organizaciones_territoriales_de_base_en_el_munici_o9ggg/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Organizaciones Territoriales de Base en el municipio de Cochabamba - PTDI"
    alt_label:
      - "infospie:layer_organizaciones_territoriales_de_base_en_el_munici_o9ggg"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_organizaciones_territoriales_de_ba_150db1d134e4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_organizaciones_territoriales_de_ba_150db1d134e4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 153121
      sha256: "7559b22ebc62f929bf9ab1ee0d4798c231c161d757871cb789d2c6c6988da7b8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_organizaciones_territoriales_de_ba_150db1d134e4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 534142
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_organizaciones_territoriales_de_ba_150db1d134e4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 149530
      sha256: "7aca59f2220c64aa3e9a062ce4c2117b1f385007a651c0a6da693009e8b4d4a8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_organizaciones_territoriales_de_base_en_el_munici_o9ggg/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_organizaciones_territoriales_de_base_en_el_munici_o9ggg/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_organizaciones_territoriales_de_base_en_el_munici_o9ggg/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.278902, -17.506702, -66.091857, -17.260448]
---

# Organizaciones Territoriales de Base en el municipio de Cochabamba - PTDI

El mapa muestra las Organizaciones Territoriales de Base - OTB en el Municipio de Cochabamba, según el PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_organizaciones_territoriales_de_base_en_el_munici_o9ggg`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_organizaciones_territoriales_de_ba_150db1d134e4`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_organizaciones_territoriales_de_ba_150db1d134e4)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 478
- **Extensión WGS84:** `[-66.278902, -17.506702, -66.091857, -17.260448]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_organizaciones_territoriales_de_base_en_el_munici_o9ggg/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_organizaciones_territoriales_de_ba_150db1d134e4) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_organizaciones_territoriales_de_ba_150db1d134e4`).
[^metadata]: Metadatos de infospie:layer_organizaciones_territoriales_de_base_en_el_munici_o9ggg en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_organizaciones_territoriales_de_base_en_el_munici_o9ggg/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_organizaciones_territoriales_de_base_en_el_munici_o9ggg/datapackage.json`).
