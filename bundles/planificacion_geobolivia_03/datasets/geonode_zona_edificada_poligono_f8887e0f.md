---
type: "Dataset"
title: "Zona Edificada Sudamérica COSIPLAN (Polígonos) (2015)"
description: "Polígonos que representan la ubicación y extensión geográfica de áreas que contienen concentración de construcciones."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_zona_edificada_poligono_f8887e0f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_zona_edificada_poligono_f8887e0f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zona_edificada_poligono_f8887e0f/metadata.json"
    title: "Metadatos de geonode:zona_edificada_poligono_f8887e0f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zona_edificada_poligono_f8887e0f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zona Edificada Sudamérica COSIPLAN (Polígonos) (2015)"
    alt_label:
      - "geonode:zona_edificada_poligono_f8887e0f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_zona_edificada_poligono_f8887e0f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_zona_edificada_poligono_f8887e0f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7408929
      sha256: "012b90d4e92a154617b984605d586a6118b9b42ed19114dda35bb353e692f265"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_zona_edificada_poligono_f8887e0f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19733890
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_zona_edificada_poligono_f8887e0f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 580195
      sha256: "7587650ae3a245cb591d13a0e5363e781e6cb2a0c8f216169802a48ea80708ff"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zona_edificada_poligono_f8887e0f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zona_edificada_poligono_f8887e0f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zona_edificada_poligono_f8887e0f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-90.971114, -54.832924, -34.845901, 11.951688]
---

# Zona Edificada Sudamérica COSIPLAN (Polígonos) (2015)

Polígonos que representan la ubicación y extensión geográfica de áreas que contienen concentración de construcciones.

## Ficha técnica

- **Capa original:** `geonode:zona_edificada_poligono_f8887e0f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_zona_edificada_poligono_f8887e0f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_zona_edificada_poligono_f8887e0f)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6425
- **Extensión WGS84:** `[-90.971114, -54.832924, -34.845901, 11.951688]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zona_edificada_poligono_f8887e0f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_zona_edificada_poligono_f8887e0f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_zona_edificada_poligono_f8887e0f`).
[^metadata]: Metadatos de geonode:zona_edificada_poligono_f8887e0f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zona_edificada_poligono_f8887e0f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zona_edificada_poligono_f8887e0f/datapackage.json`).
