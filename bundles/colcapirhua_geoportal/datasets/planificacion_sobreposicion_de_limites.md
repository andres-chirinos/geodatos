---
type: "Dataset"
title: "sobreposicion_de_limites"
description: "Layer-Group type layer: Planificacion:sobreposicion_de_limites"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "colcapirhua_geoportal"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_planificacion_sobreposicion_de_limites"
    title: "Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_planificacion_sobreposicion_de_limites)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_sobreposicion_de_limites/metadata.json"
    title: "Metadatos de Planificacion:sobreposicion_de_limites en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_sobreposicion_de_limites/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "sobreposicion_de_limites"
    alt_label:
      - "Planificacion:sobreposicion_de_limites"
      - "geodatosbolivia_colcapirhua_geoportal_planificacion_sobreposicion_de_limites"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_planificacion_sobreposicion_de_limites/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13669
      sha256: "a5da08fd5cafed6726e31a3b69efc37439e4a3d6462a980fd16fe702a9336f03"
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_planificacion_sobreposicion_de_limites/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 38726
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_sobreposicion_de_limites/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_sobreposicion_de_limites/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_sobreposicion_de_limites/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.255089, -17.428771, -66.207289, -17.349881]
---

# sobreposicion_de_limites

Layer-Group type layer: Planificacion:sobreposicion_de_limites

## Ficha técnica

- **Capa original:** `Planificacion:sobreposicion_de_limites`[^metadata]
- **Fuente:** [Geoportal del Gobierno Municipal de Colcapirhua](../services/colcapirhua_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_colcapirhua_geoportal_planificacion_sobreposicion_de_limites`](https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_planificacion_sobreposicion_de_limites)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-66.255089, -17.428771, -66.207289, -17.349881]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_sobreposicion_de_limites/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_planificacion_sobreposicion_de_limites) (`https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_planificacion_sobreposicion_de_limites`).
[^metadata]: Metadatos de Planificacion:sobreposicion_de_limites en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_sobreposicion_de_limites/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_sobreposicion_de_limites/datapackage.json`).
