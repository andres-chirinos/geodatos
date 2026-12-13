---
type: "Dataset"
title: "Vuln exposicionfisica corocoro"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_exposicionfisica_corocoro_de3e1444"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_exposicionfisica_corocoro_de3e1444)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_exposicionfisica_corocoro_de3e1444/metadata.json"
    title: "Metadatos de geonode:vuln_exposicionfisica_corocoro_de3e1444 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_exposicionfisica_corocoro_de3e1444/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vuln exposicionfisica corocoro"
    alt_label:
      - "geonode:vuln_exposicionfisica_corocoro_de3e1444"
      - "geodatosbolivia_planificacion_geobolivia_geonode_vuln_exposicionfisica_corocoro_de3e1444"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_exposicionfisica_corocoro_de3e1444/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1090841
      sha256: "0a56ce08a5e2c1c7551d13dcdb7113ed8d39c06d3f00f743594a47b324fa359c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_exposicionfisica_corocoro_de3e1444/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5860719
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_exposicionfisica_corocoro_de3e1444/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 718457
      sha256: "c788c04910dc305934ae01ce82609754b69afd4dbc8950496bbe3e059dad2e0e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_exposicionfisica_corocoro_de3e1444/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_exposicionfisica_corocoro_de3e1444/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_exposicionfisica_corocoro_de3e1444/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.745052, -17.352645, -68.088512, -17.009277]
---

# Vuln exposicionfisica corocoro

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:vuln_exposicionfisica_corocoro_de3e1444`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_vuln_exposicionfisica_corocoro_de3e1444`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_exposicionfisica_corocoro_de3e1444)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9301
- **Extensión WGS84:** `[-68.745052, -17.352645, -68.088512, -17.009277]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_exposicionfisica_corocoro_de3e1444/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_exposicionfisica_corocoro_de3e1444) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_exposicionfisica_corocoro_de3e1444`).
[^metadata]: Metadatos de geonode:vuln_exposicionfisica_corocoro_de3e1444 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_exposicionfisica_corocoro_de3e1444/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_exposicionfisica_corocoro_de3e1444/datapackage.json`).
