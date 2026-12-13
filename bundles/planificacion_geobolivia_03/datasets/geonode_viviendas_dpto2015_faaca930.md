---
type: "Dataset"
title: "Viviendas Concluidas por Departamento (2015)"
description: "Información geoespacial de la identifica un total de 18.507 viviendas concluidas por departamento en la gestión 2015 en el territorio nacional, lo que mejora la calidad de vida de la población boliviana. Fuente Agencia Estatal de Vivienda."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2015_faaca930"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2015_faaca930)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2015_faaca930/metadata.json"
    title: "Metadatos de geonode:viviendas_dpto2015_faaca930 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2015_faaca930/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Viviendas Concluidas por Departamento (2015)"
    alt_label:
      - "geonode:viviendas_dpto2015_faaca930"
      - "geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2015_faaca930"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2015_faaca930/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2836937
      sha256: "84db4067dd98780e69c5a195bd180046ec087653702268c0e158d63d7d0c04eb"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2015_faaca930/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9084371
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2015_faaca930/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 439513
      sha256: "8ca745110c41b9fc6ded38b0211bff12f21fe579be62ec008ddb16016677dada"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2015_faaca930/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2015_faaca930/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2015_faaca930/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# Viviendas Concluidas por Departamento (2015)

Información geoespacial de la identifica un total de 18.507 viviendas concluidas por departamento en la gestión 2015 en el territorio nacional, lo que mejora la calidad de vida de la población boliviana. Fuente Agencia Estatal de Vivienda.

## Ficha técnica

- **Capa original:** `geonode:viviendas_dpto2015_faaca930`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2015_faaca930`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2015_faaca930)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2015_faaca930/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2015_faaca930) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2015_faaca930`).
[^metadata]: Metadatos de geonode:viviendas_dpto2015_faaca930 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2015_faaca930/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2015_faaca930/datapackage.json`).
