---
type: "Dataset"
title: "Ríos del Municipio El Alto (2015)"
description: "Información geoespacial de los principales ríos que se encuentran en el Municipio de El Alto, los ríos que cruzan la ciudad se encuentran en la zona norte (distritos 4, 5, 7, 9, 11 y 13), los cuales nacen al pie de los nevados y corren paralelos hacia el sur, entre los principales se tienen: Río Se…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_rios_0b9e92d7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_rios_0b9e92d7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_rios_0b9e92d7/metadata.json"
    title: "Metadatos de geonode:elalto_rios_0b9e92d7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_rios_0b9e92d7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ríos del Municipio El Alto (2015)"
    alt_label:
      - "geonode:elalto_rios_0b9e92d7"
      - "geodatosbolivia_planificacion_geobolivia_geonode_elalto_rios_0b9e92d7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_rios_0b9e92d7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 387456
      sha256: "95828005e1e25c63fa5c1bbbd6d2d79e59e6557245cdee905b964f37604e8521"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_rios_0b9e92d7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1200790
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_rios_0b9e92d7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 109162
      sha256: "c3a72b4c861391a6f732142323c339a5bac8fe0e599a27bc68f9f9120572b4ed"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_rios_0b9e92d7/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_rios_0b9e92d7/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_rios_0b9e92d7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.441784, -16.775889, -68.064588, -16.179691]
---

# Ríos del Municipio El Alto (2015)

Información geoespacial de los principales ríos que se encuentran en el Municipio de El Alto, los ríos que cruzan la ciudad se encuentran en la zona norte (distritos 4, 5, 7, 9, 11 y 13), los cuales nacen al pie de los nevados y corren paralelos hacia el sur, entre los principales se tienen: Río Seco, Río Seque, Río Negro, al sur del Municipio se tienen los ríos Achicala y Oripacha que pasan por los distritos 8 y 10. Información obtenida del Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto.

## Ficha técnica

- **Capa original:** `geonode:elalto_rios_0b9e92d7`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_elalto_rios_0b9e92d7`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_rios_0b9e92d7)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 821
- **Extensión WGS84:** `[-68.441784, -16.775889, -68.064588, -16.179691]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_rios_0b9e92d7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_rios_0b9e92d7) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_rios_0b9e92d7`).
[^metadata]: Metadatos de geonode:elalto_rios_0b9e92d7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_rios_0b9e92d7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_rios_0b9e92d7/datapackage.json`).
