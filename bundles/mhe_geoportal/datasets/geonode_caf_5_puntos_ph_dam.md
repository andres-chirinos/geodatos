---
type: "Dataset"
title: "CAF_5_Puntos_PH_DAM"
description: "Capa vectorial geonode:CAF_5_Puntos_PH_DAM de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_caf_5_puntos_ph_dam"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_caf_5_puntos_ph_dam)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_5_puntos_ph_dam/metadata.json"
    title: "Metadatos de geonode:CAF_5_Puntos_PH_DAM en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_5_puntos_ph_dam/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CAF_5_Puntos_PH_DAM"
    alt_label:
      - "geonode:CAF_5_Puntos_PH_DAM"
      - "geodatosbolivia_mhe_geoportal_geonode_caf_5_puntos_ph_dam"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_caf_5_puntos_ph_dam/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11352
      sha256: "d18ca55e97bcf0d96d1b88c3489e9c56817f9efd3411ea64fd1bad0eda1e88d9"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_caf_5_puntos_ph_dam/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 32298
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_caf_5_puntos_ph_dam/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 29781
      sha256: "e01359e2a5b81b2a3410efe2e77a159163bf85f2ab2a9575209b4c05229d8eaa"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_5_puntos_ph_dam/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_5_puntos_ph_dam/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_5_puntos_ph_dam/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.730972, -21.26366, -62.76304, -10.848991]
---

# CAF_5_Puntos_PH_DAM

Capa vectorial geonode:CAF_5_Puntos_PH_DAM de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:CAF_5_Puntos_PH_DAM`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_caf_5_puntos_ph_dam`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_caf_5_puntos_ph_dam)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 53
- **Extensión WGS84:** `[-68.730972, -21.26366, -62.76304, -10.848991]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_5_puntos_ph_dam/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_caf_5_puntos_ph_dam) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_caf_5_puntos_ph_dam`).
[^metadata]: Metadatos de geonode:CAF_5_Puntos_PH_DAM en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_5_puntos_ph_dam/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_5_puntos_ph_dam/datapackage.json`).
