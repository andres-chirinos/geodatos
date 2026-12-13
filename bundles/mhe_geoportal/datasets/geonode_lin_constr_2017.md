---
type: "Dataset"
title: "Lin_constr_2017"
description: "Capa vectorial geonode:Lin_constr_2017 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lin_constr_2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_lin_constr_2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lin_constr_2017/metadata.json"
    title: "Metadatos de geonode:Lin_constr_2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lin_constr_2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Lin_constr_2017"
    alt_label:
      - "geonode:Lin_constr_2017"
      - "geodatosbolivia_mhe_geoportal_geonode_lin_constr_2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lin_constr_2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11272
      sha256: "0d3ba31f701afcc895eafe75e6282b872e59cd7d0c7afad39dc135d4a5444648"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lin_constr_2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18746
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lin_constr_2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22428
      sha256: "1dc06578ca7fb099246445c639594893fa26e28bb0321d24c7846f81369ae432"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lin_constr_2017/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lin_constr_2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lin_constr_2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.361093, -21.999187, -62.641788, -15.844642]
---

# Lin_constr_2017

Capa vectorial geonode:Lin_constr_2017 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Lin_constr_2017`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_lin_constr_2017`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lin_constr_2017)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-68.361093, -21.999187, -62.641788, -15.844642]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lin_constr_2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_lin_constr_2017) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lin_constr_2017`).
[^metadata]: Metadatos de geonode:Lin_constr_2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lin_constr_2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lin_constr_2017/datapackage.json`).
