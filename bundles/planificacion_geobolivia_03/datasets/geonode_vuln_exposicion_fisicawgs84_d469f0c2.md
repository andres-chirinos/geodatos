---
type: "Dataset"
title: "Vuln exposicion fisica"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_exposicion_fisicawgs84_d469f0c2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_exposicion_fisicawgs84_d469f0c2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_exposicion_fisicawgs84_d469f0c2/metadata.json"
    title: "Metadatos de geonode:vuln_exposicion_fisicawgs84_d469f0c2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_exposicion_fisicawgs84_d469f0c2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vuln exposicion fisica"
    alt_label:
      - "geonode:vuln_exposicion_fisicawgs84_d469f0c2"
      - "geodatosbolivia_planificacion_geobolivia_geonode_vuln_exposicion_fisicawgs84_d469f0c2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_exposicion_fisicawgs84_d469f0c2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 905018
      sha256: "eb980e822ff1c86e1ee446163572db8c8d8a7337eeef557fd2e560f29c015a92"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_exposicion_fisicawgs84_d469f0c2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4746019
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_exposicion_fisicawgs84_d469f0c2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 693138
      sha256: "702e207f784062919e5b9b27739afb75a1d3a4f9c3f54c601ae34a9c12379085"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_exposicion_fisicawgs84_d469f0c2/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_exposicion_fisicawgs84_d469f0c2/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_exposicion_fisicawgs84_d469f0c2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.904459, -16.219918, -68.493637, -15.853484]
---

# Vuln exposicion fisica

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:vuln_exposicion_fisicawgs84_d469f0c2`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_vuln_exposicion_fisicawgs84_d469f0c2`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_exposicion_fisicawgs84_d469f0c2)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7893
- **Extensión WGS84:** `[-68.904459, -16.219918, -68.493637, -15.853484]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_exposicion_fisicawgs84_d469f0c2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_exposicion_fisicawgs84_d469f0c2) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_exposicion_fisicawgs84_d469f0c2`).
[^metadata]: Metadatos de geonode:vuln_exposicion_fisicawgs84_d469f0c2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_exposicion_fisicawgs84_d469f0c2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_exposicion_fisicawgs84_d469f0c2/datapackage.json`).
