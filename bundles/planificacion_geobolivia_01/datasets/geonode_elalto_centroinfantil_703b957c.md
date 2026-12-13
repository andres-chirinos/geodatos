---
type: "Dataset"
title: "Localización de Centros Infantiles Municipio El Alto (2015)"
description: "La información geográfica muestra la ubicación y características de los Centros Infantiles del Municipio de El Alto, con sistema de referencia WGS84, proyección UTM Zona 19 Sur a escala 1:1000. Obtenida a través de relevamiento de campo. Fuente Altas Geográfico del Municipio de El Alto presentado e…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_centroinfantil_703b957c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_centroinfantil_703b957c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_centroinfantil_703b957c/metadata.json"
    title: "Metadatos de geonode:elalto_centroinfantil_703b957c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_centroinfantil_703b957c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Centros Infantiles Municipio El Alto (2015)"
    alt_label:
      - "geonode:elalto_centroinfantil_703b957c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_elalto_centroinfantil_703b957c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_centroinfantil_703b957c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12100
      sha256: "25e3790ac18d333a2f2ac7c96ddfc34b79af493ee6388aee65d93b54bd488ed5"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_centroinfantil_703b957c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 29273
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_centroinfantil_703b957c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24133
      sha256: "1c0cb5b48c50af474fea9b51ff146de69b79ed0f42845d244f8922a27e5ea8b2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_centroinfantil_703b957c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_centroinfantil_703b957c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_centroinfantil_703b957c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.242679, -16.561061, -68.157219, -16.472475]
---

# Localización de Centros Infantiles Municipio El Alto (2015)

La información geográfica muestra la ubicación y características de los Centros Infantiles del Municipio de El Alto, con sistema de referencia WGS84, proyección UTM Zona 19 Sur a escala 1:1000. Obtenida a través de relevamiento de campo. Fuente Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto.

## Ficha técnica

- **Capa original:** `geonode:elalto_centroinfantil_703b957c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_elalto_centroinfantil_703b957c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_centroinfantil_703b957c)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 41
- **Extensión WGS84:** `[-68.242679, -16.561061, -68.157219, -16.472475]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_centroinfantil_703b957c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_centroinfantil_703b957c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_centroinfantil_703b957c`).
[^metadata]: Metadatos de geonode:elalto_centroinfantil_703b957c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_centroinfantil_703b957c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_centroinfantil_703b957c/datapackage.json`).
