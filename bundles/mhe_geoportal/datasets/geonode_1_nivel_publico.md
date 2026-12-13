---
type: "Dataset"
title: "_1_Nivel_Publico"
description: "Capa vectorial geonode:_1_Nivel_Publico de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_1_nivel_publico"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_1_nivel_publico)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_1_nivel_publico/metadata.json"
    title: "Metadatos de geonode:_1_Nivel_Publico en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_1_nivel_publico/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "_1_Nivel_Publico"
    alt_label:
      - "geonode:_1_Nivel_Publico"
      - "geodatosbolivia_mhe_geoportal_geonode_1_nivel_publico"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_1_nivel_publico/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12700
      sha256: "84ba3a15af94370fe46fb410165e11d91cef3798ec30cfbb5c73e4dd58edd1b6"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_1_nivel_publico/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 54622
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_1_nivel_publico/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 34968
      sha256: "b147ccf832878babb6e5e95319258e9c08bd2b4e4e766470dfac22523a4206cf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_1_nivel_publico/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_1_nivel_publico/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_1_nivel_publico/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.250299, -16.629645, -68.013, -16.441354]
---

# _1_Nivel_Publico

Capa vectorial geonode:_1_Nivel_Publico de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:_1_Nivel_Publico`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_1_nivel_publico`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_1_nivel_publico)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 136
- **Extensión WGS84:** `[-68.250299, -16.629645, -68.013, -16.441354]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_1_nivel_publico/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_1_nivel_publico) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_1_nivel_publico`).
[^metadata]: Metadatos de geonode:_1_Nivel_Publico en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_1_nivel_publico/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_1_nivel_publico/datapackage.json`).
