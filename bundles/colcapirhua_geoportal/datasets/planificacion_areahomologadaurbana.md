---
type: "Dataset"
title: "areaHomologadaUrbana"
description: "Área Homologada Urbana del Gobierno Autónomo Municipal de Colcapirhua"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "colcapirhua_geoportal"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_planificacion_areahomologadaurbana"
    title: "Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_planificacion_areahomologadaurbana)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_areahomologadaurbana/metadata.json"
    title: "Metadatos de Planificacion:areaHomologadaUrbana en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_areahomologadaurbana/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "areaHomologadaUrbana"
    alt_label:
      - "Planificacion:areaHomologadaUrbana"
      - "geodatosbolivia_colcapirhua_geoportal_planificacion_areahomologadaurbana"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_planificacion_areahomologadaurbana/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6521
      sha256: "d62570c025d280769529d60eb696ed13e4773c037c82e39c039a189f0437f1d6"
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_planificacion_areahomologadaurbana/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12983
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/colcapirhua_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_areahomologadaurbana/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_areahomologadaurbana/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_areahomologadaurbana/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.25644, -17.412571, -66.207421, -17.350107]
---

# areaHomologadaUrbana

Área Homologada Urbana del Gobierno Autónomo Municipal de Colcapirhua

## Ficha técnica

- **Capa original:** `Planificacion:areaHomologadaUrbana`[^metadata]
- **Fuente:** [Geoportal del Gobierno Municipal de Colcapirhua](../services/colcapirhua_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_colcapirhua_geoportal_planificacion_areahomologadaurbana`](https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_planificacion_areahomologadaurbana)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.25644, -17.412571, -66.207421, -17.350107]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_areahomologadaurbana/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_planificacion_areahomologadaurbana) (`https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_planificacion_areahomologadaurbana`).
[^metadata]: Metadatos de Planificacion:areaHomologadaUrbana en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_areahomologadaurbana/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_areahomologadaurbana/datapackage.json`).
