---
type: "Dataset"
title: "Vuln exposicionfisica callapa"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_exposicionfisica_callapa_139fe444"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_exposicionfisica_callapa_139fe444)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_exposicionfisica_callapa_139fe444/metadata.json"
    title: "Metadatos de geonode:vuln_exposicionfisica_callapa_139fe444 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_exposicionfisica_callapa_139fe444/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vuln exposicionfisica callapa"
    alt_label:
      - "geonode:vuln_exposicionfisica_callapa_139fe444"
      - "geodatosbolivia_planificacion_geobolivia_geonode_vuln_exposicionfisica_callapa_139fe444"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_exposicionfisica_callapa_139fe444/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2251279
      sha256: "70a931bd3395794424a6e267f926f442a3d71b16aa1ee46a6c9cc31edee24973"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_exposicionfisica_callapa_139fe444/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12253450
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_exposicionfisica_callapa_139fe444/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2531366
      sha256: "18cda655544681dd085a76ab28d494a1d76a850bf987742edbb27d35290ddb34"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_exposicionfisica_callapa_139fe444/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_exposicionfisica_callapa_139fe444/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_exposicionfisica_callapa_139fe444/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.558759, -17.618812, -68.153116, -17.194187]
---

# Vuln exposicionfisica callapa

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:vuln_exposicionfisica_callapa_139fe444`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_vuln_exposicionfisica_callapa_139fe444`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_exposicionfisica_callapa_139fe444)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20139
- **Extensión WGS84:** `[-68.558759, -17.618812, -68.153116, -17.194187]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_exposicionfisica_callapa_139fe444/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_exposicionfisica_callapa_139fe444) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_exposicionfisica_callapa_139fe444`).
[^metadata]: Metadatos de geonode:vuln_exposicionfisica_callapa_139fe444 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_exposicionfisica_callapa_139fe444/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_exposicionfisica_callapa_139fe444/datapackage.json`).
