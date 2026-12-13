---
type: "Dataset"
title: "Datos_Jmmy"
description: "Capa vectorial geonode:Datos_Jmmy de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_datos_jmmy"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_datos_jmmy)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_datos_jmmy/metadata.json"
    title: "Metadatos de geonode:Datos_Jmmy en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_datos_jmmy/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Datos_Jmmy"
    alt_label:
      - "geonode:Datos_Jmmy"
      - "geodatosbolivia_mhe_geoportal_geonode_datos_jmmy"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_datos_jmmy/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1782
      sha256: "bdf1ad825344854b96ea306a26b7a51d35f6b90b64ac6f63e8d19bb9c3d7a1e1"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_datos_jmmy/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 807
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_datos_jmmy/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17440
      sha256: "e46f976fb457303296af16a3704d8d8e4d765bb366864f5bdaa01528aab74bba"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_datos_jmmy/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_datos_jmmy/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_datos_jmmy/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.278793, -16.989294, -62.523796, -16.515481]
---

# Datos_Jmmy

Capa vectorial geonode:Datos_Jmmy de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Datos_Jmmy`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_datos_jmmy`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_datos_jmmy)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-63.278793, -16.989294, -62.523796, -16.515481]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_datos_jmmy/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_datos_jmmy) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_datos_jmmy`).
[^metadata]: Metadatos de geonode:Datos_Jmmy en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_datos_jmmy/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_datos_jmmy/datapackage.json`).
