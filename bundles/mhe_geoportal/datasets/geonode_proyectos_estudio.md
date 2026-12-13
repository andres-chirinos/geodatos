---
type: "Dataset"
title: "Proyectos_Estudio"
description: "Capa vectorial geonode:Proyectos_Estudio de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mhe_geoportal"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_proyectos_estudio"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_proyectos_estudio)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_proyectos_estudio/metadata.json"
    title: "Metadatos de geonode:Proyectos_Estudio en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_proyectos_estudio/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos_Estudio"
    alt_label:
      - "geonode:Proyectos_Estudio"
      - "geodatosbolivia_mhe_geoportal_geonode_proyectos_estudio"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_proyectos_estudio/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3917
      sha256: "2424c9f1694555d1385b127a35ad502b5d188dc2c8ce369ab8788baaab8bb0bd"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_proyectos_estudio/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3006
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_proyectos_estudio/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23040
      sha256: "7e1614780c77cd3ed5637718ce82701cf750dfe64b59db302e0335fb29be7427"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mhe_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_proyectos_estudio/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_proyectos_estudio/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_proyectos_estudio/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.360446, -18.381715, -63.154441, -16.641625]
---

# Proyectos_Estudio

Capa vectorial geonode:Proyectos_Estudio de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Proyectos_Estudio`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_proyectos_estudio`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_proyectos_estudio)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-68.360446, -18.381715, -63.154441, -16.641625]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_proyectos_estudio/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_proyectos_estudio) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_proyectos_estudio`).
[^metadata]: Metadatos de geonode:Proyectos_Estudio en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_proyectos_estudio/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_proyectos_estudio/datapackage.json`).
