---
type: "Dataset"
title: "_1_Nivel_Poligo"
description: "Capa vectorial geonode:_1_Nivel_Poligo de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_1_nivel_poligo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_1_nivel_poligo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_1_nivel_poligo/metadata.json"
    title: "Metadatos de geonode:_1_Nivel_Poligo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_1_nivel_poligo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "_1_Nivel_Poligo"
    alt_label:
      - "geonode:_1_Nivel_Poligo"
      - "geodatosbolivia_mhe_geoportal_geonode_1_nivel_poligo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_1_nivel_poligo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16051
      sha256: "4c8d8f2cc9450f6ce5965a049e794f64c0a045f8b18331e97778892913431802"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_1_nivel_poligo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 74916
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_1_nivel_poligo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 73060
      sha256: "64c74a1c5d4592f1c28a486700aaca5d054cb336d8c82624aa9e6c5e6f6a818e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_1_nivel_poligo/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_1_nivel_poligo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_1_nivel_poligo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.262151, -16.639049, -68.001148, -16.43195]
---

# _1_Nivel_Poligo

Capa vectorial geonode:_1_Nivel_Poligo de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:_1_Nivel_Poligo`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_1_nivel_poligo`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_1_nivel_poligo)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 123
- **Extensión WGS84:** `[-68.262151, -16.639049, -68.001148, -16.43195]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_1_nivel_poligo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_1_nivel_poligo) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_1_nivel_poligo`).
[^metadata]: Metadatos de geonode:_1_Nivel_Poligo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_1_nivel_poligo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_1_nivel_poligo/datapackage.json`).
