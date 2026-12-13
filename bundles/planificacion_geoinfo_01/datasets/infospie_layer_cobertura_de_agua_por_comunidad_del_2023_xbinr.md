---
type: "Dataset"
title: "Cobertura de agua por comunidad del 2023"
description: "El mapa de cobertura de agua a nivel de comunidad al mes de noviembre de 2023, presenta la proporción de población que tiene acceso a una fuente mejorada de agua. Es decir, aquella que tiene conexión domiciliaria, pileta pública, pozo perforado con bomba o cosecha de agua de lluvia. Adicionalmente…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_comunidad_del_2023_xbinr"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_comunidad_del_2023_xbinr)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_comunidad_del_2023_xbinr/metadata.json"
    title: "Metadatos de infospie:layer_cobertura_de_agua_por_comunidad_del_2023_xbinr en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_comunidad_del_2023_xbinr/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura de agua por comunidad del 2023"
    alt_label:
      - "infospie:layer_cobertura_de_agua_por_comunidad_del_2023_xbinr"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_comunidad_del_2023_xbinr"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_comunidad_del_2023_xbinr/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1022723
      sha256: "6f66628d2c58809e899e8aaad6628f5c23b9d2a753ea33bdf729ee988440d769"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_comunidad_del_2023_xbinr/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7390738
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_comunidad_del_2023_xbinr/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 477769
      sha256: "faaf5589f7d51998cead868952d716c9b55120b3bb56a187608c3c63d08b2ebf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_comunidad_del_2023_xbinr/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_comunidad_del_2023_xbinr/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_comunidad_del_2023_xbinr/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.555676, -22.851619, -57.564322, -9.834184]
---

# Cobertura de agua por comunidad del 2023

El mapa de cobertura de agua a nivel de comunidad al mes de noviembre de 2023, presenta la proporción de población que tiene acceso a una fuente mejorada de agua. Es decir, aquella que tiene conexión domiciliaria, pileta pública, pozo perforado con bomba o cosecha de agua de lluvia. Adicionalmente en el área rural, se toma en cuenta, a los manantiales protegidos y pozos excavados con bomba.

## Ficha técnica

- **Capa original:** `infospie:layer_cobertura_de_agua_por_comunidad_del_2023_xbinr`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_comunidad_del_2023_xbinr`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_comunidad_del_2023_xbinr)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19419
- **Extensión WGS84:** `[-69.555676, -22.851619, -57.564322, -9.834184]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_comunidad_del_2023_xbinr/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_comunidad_del_2023_xbinr) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_comunidad_del_2023_xbinr`).
[^metadata]: Metadatos de infospie:layer_cobertura_de_agua_por_comunidad_del_2023_xbinr en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_comunidad_del_2023_xbinr/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_comunidad_del_2023_xbinr/datapackage.json`).
