---
type: "Dataset"
title: "MedinaTen_2016"
description: "Capa vectorial geonode:MedinaTen_2016 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_medinaten_2016"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_medinaten_2016)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_medinaten_2016/metadata.json"
    title: "Metadatos de geonode:MedinaTen_2016 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_medinaten_2016/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "MedinaTen_2016"
    alt_label:
      - "geonode:MedinaTen_2016"
      - "geodatosbolivia_mhe_geoportal_geonode_medinaten_2016"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_medinaten_2016/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 24503750
      sha256: "405ce6f77ac67b542c38f20f55ec40d3406bcba059b85df0a8553dee65766e2c"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_medinaten_2016/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 112776396
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_medinaten_2016/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6861072
      sha256: "b0b7b8c09708f58dbf451efa2cfe5f6c6ee63ae1cd245beb8e8f55018e54e038"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_medinaten_2016/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_medinaten_2016/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_medinaten_2016/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.535837, -22.864232, -57.700456, -10.731312]
---

# MedinaTen_2016

Capa vectorial geonode:MedinaTen_2016 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:MedinaTen_2016`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_medinaten_2016`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_medinaten_2016)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 348862
- **Extensión WGS84:** `[-69.535837, -22.864232, -57.700456, -10.731312]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_medinaten_2016/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_medinaten_2016) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_medinaten_2016`).
[^metadata]: Metadatos de geonode:MedinaTen_2016 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_medinaten_2016/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_medinaten_2016/datapackage.json`).
