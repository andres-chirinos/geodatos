---
type: "Dataset"
title: "TRANSFORMADORES2"
description: "Capa vectorial geonode:TRANSFORMADORES2 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_transformadores2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_transformadores2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transformadores2/metadata.json"
    title: "Metadatos de geonode:TRANSFORMADORES2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transformadores2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "TRANSFORMADORES2"
    alt_label:
      - "geonode:TRANSFORMADORES2"
      - "geodatosbolivia_mhe_geoportal_geonode_transformadores2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_transformadores2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 227283
      sha256: "681013cf372e528f6b9912d54b4adfb3be549e2739705f65673528dd52d70c38"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_transformadores2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4111299
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_transformadores2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 108726
      sha256: "01dd4fc8e7ad4654f7a5bea23eb0ba97af7e57b1b8cdbb952d4dffd75319724b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transformadores2/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transformadores2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transformadores2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.040685, -19.857005, -66.202182, -16.548522]
---

# TRANSFORMADORES2

Capa vectorial geonode:TRANSFORMADORES2 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:TRANSFORMADORES2`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_transformadores2`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_transformadores2)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3418
- **Extensión WGS84:** `[-69.040685, -19.857005, -66.202182, -16.548522]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transformadores2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_transformadores2) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_transformadores2`).
[^metadata]: Metadatos de geonode:TRANSFORMADORES2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transformadores2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transformadores2/datapackage.json`).
