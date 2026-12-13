---
type: "Dataset"
title: "Vendedores en Mercados por Rubro de Venta Según Distrito, Anuario Estadístico (2018)"
description: "Información geoespacial de la cantidad de vendedores en mercados por rubro de venta (abarrotes, artículos de bazar, carnes y pescados, comidas y refrescos, flores y plantas, friales, legumbres y frutas, pan y galletas, productos lácteos, varios) según distrito. Elaborado por la Dirección de Investi…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vendedores_en_mercados_por_rubro_venta_f41cd572"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vendedores_en_mercados_por_rubro_venta_f41cd572)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vendedores_en_mercados_por_rubro_venta_f41cd572/metadata.json"
    title: "Metadatos de geonode:vendedores_en_mercados_por_rubro_venta_f41cd572 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vendedores_en_mercados_por_rubro_venta_f41cd572/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vendedores en Mercados por Rubro de Venta Según Distrito, Anuario Estadístico (2018)"
    alt_label:
      - "geonode:vendedores_en_mercados_por_rubro_venta_f41cd572"
      - "geodatosbolivia_planificacion_geobolivia_geonode_vendedores_en_mercados_por_rubro_venta_f41cd572"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vendedores_en_mercados_por_rubro_venta_f41cd572/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 156386
      sha256: "e7db80b5ee5a64b6a19ce801cf29eac2e7410e0a11800a30de43b97527370ea6"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vendedores_en_mercados_por_rubro_venta_f41cd572/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 467931
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vendedores_en_mercados_por_rubro_venta_f41cd572/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 52556
      sha256: "364affd9831e4a0699f520493c856c71778a4639606295741af2bb45307d5341"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vendedores_en_mercados_por_rubro_venta_f41cd572/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vendedores_en_mercados_por_rubro_venta_f41cd572/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vendedores_en_mercados_por_rubro_venta_f41cd572/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261104, -16.608977, -67.623439, -15.496734]
---

# Vendedores en Mercados por Rubro de Venta Según Distrito, Anuario Estadístico (2018)

Información geoespacial de la cantidad de vendedores en mercados por rubro de venta (abarrotes, artículos de bazar, carnes y pescados, comidas y refrescos, flores y plantas, friales, legumbres y frutas, pan y galletas, productos lácteos, varios) según distrito. Elaborado por la Dirección de Investigación e Información Municipal. Dato obtenido del geoportal IDE La Paz en fecha octubre del 2022.

## Ficha técnica

- **Capa original:** `geonode:vendedores_en_mercados_por_rubro_venta_f41cd572`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_vendedores_en_mercados_por_rubro_venta_f41cd572`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vendedores_en_mercados_por_rubro_venta_f41cd572)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 23
- **Extensión WGS84:** `[-68.261104, -16.608977, -67.623439, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vendedores_en_mercados_por_rubro_venta_f41cd572/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vendedores_en_mercados_por_rubro_venta_f41cd572) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vendedores_en_mercados_por_rubro_venta_f41cd572`).
[^metadata]: Metadatos de geonode:vendedores_en_mercados_por_rubro_venta_f41cd572 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vendedores_en_mercados_por_rubro_venta_f41cd572/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vendedores_en_mercados_por_rubro_venta_f41cd572/datapackage.json`).
