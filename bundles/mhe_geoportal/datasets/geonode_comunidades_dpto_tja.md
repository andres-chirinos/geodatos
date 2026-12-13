---
type: "Dataset"
title: "Comunidades_Dpto_Tja"
description: "Capa vectorial geonode:Comunidades_Dpto_Tja de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_comunidades_dpto_tja"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_comunidades_dpto_tja)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_comunidades_dpto_tja/metadata.json"
    title: "Metadatos de geonode:Comunidades_Dpto_Tja en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_comunidades_dpto_tja/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Comunidades_Dpto_Tja"
    alt_label:
      - "geonode:Comunidades_Dpto_Tja"
      - "geodatosbolivia_mhe_geoportal_geonode_comunidades_dpto_tja"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_comunidades_dpto_tja/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 44781
      sha256: "5f5968e9ba8d59953cfaf22152d7a5ca43ecd01561be33d0d5a0dbcbff2df2df"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_comunidades_dpto_tja/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 270553
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_comunidades_dpto_tja/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46401
      sha256: "bf12d98fefd7ba02376c6893196683d9d8ca4048662fa4e11dc3b8934c78c695"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_comunidades_dpto_tja/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_comunidades_dpto_tja/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_comunidades_dpto_tja/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.362023, -22.851619, -62.477322, -20.706253]
---

# Comunidades_Dpto_Tja

Capa vectorial geonode:Comunidades_Dpto_Tja de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Comunidades_Dpto_Tja`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_comunidades_dpto_tja`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_comunidades_dpto_tja)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 745
- **Extensión WGS84:** `[-65.362023, -22.851619, -62.477322, -20.706253]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_comunidades_dpto_tja/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_comunidades_dpto_tja) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_comunidades_dpto_tja`).
[^metadata]: Metadatos de geonode:Comunidades_Dpto_Tja en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_comunidades_dpto_tja/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_comunidades_dpto_tja/datapackage.json`).
