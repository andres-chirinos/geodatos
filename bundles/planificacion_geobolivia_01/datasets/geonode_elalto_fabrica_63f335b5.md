---
type: "Dataset"
title: "Fábricas del Municipio El Alto (2015)"
description: "Información geoespacial de la localización de las fábricas que están en el Municipio de El Alto, las fábricas también denominadas planta industrial o recinto fabril, es un lugar físico, abastecido de máquinas, herramientas o espacio, necesarios para la elaboración de algún objeto, material o servic…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_fabrica_63f335b5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_fabrica_63f335b5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_fabrica_63f335b5/metadata.json"
    title: "Metadatos de geonode:elalto_fabrica_63f335b5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_fabrica_63f335b5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Fábricas del Municipio El Alto (2015)"
    alt_label:
      - "geonode:elalto_fabrica_63f335b5"
      - "geodatosbolivia_planificacion_geobolivia_geonode_elalto_fabrica_63f335b5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_fabrica_63f335b5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12017
      sha256: "f981fc2af8ada17f45463d14667a1e461f800760f8cb404e27f68199a88e87c5"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_fabrica_63f335b5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28324
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_fabrica_63f335b5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23381
      sha256: "c188b148d4b493efbba78b468587f39ed2985bebb778134d62f74d4903211a97"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_fabrica_63f335b5/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_fabrica_63f335b5/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_fabrica_63f335b5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.234954, -16.568166, -68.168698, -16.487928]
---

# Fábricas del Municipio El Alto (2015)

Información geoespacial de la localización de las fábricas que están en el Municipio de El Alto, las fábricas también denominadas planta industrial o recinto fabril, es un lugar físico, abastecido de máquinas, herramientas o espacio, necesarios para la elaboración de algún objeto, material o servicio. Información obtenida del Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto.

## Ficha técnica

- **Capa original:** `geonode:elalto_fabrica_63f335b5`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_elalto_fabrica_63f335b5`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_fabrica_63f335b5)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 40
- **Extensión WGS84:** `[-68.234954, -16.568166, -68.168698, -16.487928]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_fabrica_63f335b5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_fabrica_63f335b5) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_fabrica_63f335b5`).
[^metadata]: Metadatos de geonode:elalto_fabrica_63f335b5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_fabrica_63f335b5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_fabrica_63f335b5/datapackage.json`).
