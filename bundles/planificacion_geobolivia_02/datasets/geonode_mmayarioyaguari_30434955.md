---
type: "Dataset"
title: "Área Protegida Municipal Reserva Histórica y de Agua Río Yaguarí - GAM Vallegrande"
description: "Información geográfica del Área Protegida Municipal Reserva Histórica y de Agua Río Yaguarí, creada mediante Ley Municipal Nº 22 de fecha 29 de enero de 2018, para proteger y preservar esta fuente histórica de provisión de agua."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmayarioyaguari_30434955"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmayarioyaguari_30434955)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayarioyaguari_30434955/metadata.json"
    title: "Metadatos de geonode:mmayarioyaguari_30434955 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayarioyaguari_30434955/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Protegida Municipal Reserva Histórica y de Agua Río Yaguarí - GAM Vallegrande"
    alt_label:
      - "geonode:mmayarioyaguari_30434955"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mmayarioyaguari_30434955"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmayarioyaguari_30434955/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6659
      sha256: "c1e66042b34c2f330b21f841b6fb27dd2b93be0fbcc44284aa16a156761bbbad"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmayarioyaguari_30434955/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3080
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmayarioyaguari_30434955/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17692
      sha256: "2d0b79d9184a78a060ecb144f27964649da331775ab164203601eca2b20df36a"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayarioyaguari_30434955/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayarioyaguari_30434955/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayarioyaguari_30434955/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.142105, -18.505388, -64.111498, -18.487354]
---

# Área Protegida Municipal Reserva Histórica y de Agua Río Yaguarí - GAM Vallegrande

Información geográfica del Área Protegida Municipal Reserva Histórica y de Agua Río Yaguarí, creada mediante Ley Municipal Nº 22 de fecha 29 de enero de 2018, para proteger y preservar esta fuente histórica de provisión de agua.

## Ficha técnica

- **Capa original:** `geonode:mmayarioyaguari_30434955`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mmayarioyaguari_30434955`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmayarioyaguari_30434955)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.142105, -18.505388, -64.111498, -18.487354]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayarioyaguari_30434955/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmayarioyaguari_30434955) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmayarioyaguari_30434955`).
[^metadata]: Metadatos de geonode:mmayarioyaguari_30434955 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayarioyaguari_30434955/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmayarioyaguari_30434955/datapackage.json`).
