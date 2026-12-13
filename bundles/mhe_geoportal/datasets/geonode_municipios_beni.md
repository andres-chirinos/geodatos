---
type: "Dataset"
title: "Municipios_beni"
description: "Capa vectorial geonode:Municipios_beni de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_municipios_beni"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_municipios_beni)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_municipios_beni/metadata.json"
    title: "Metadatos de geonode:Municipios_beni en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_municipios_beni/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios_beni"
    alt_label:
      - "geonode:Municipios_beni"
      - "geodatosbolivia_mhe_geoportal_geonode_municipios_beni"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_municipios_beni/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 897097
      sha256: "de96e732f9320b46cae9f45ea176cac221063cc27c0fcc8bd84d550b4cc7d6cb"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_municipios_beni/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2080749
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_municipios_beni/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 153118
      sha256: "f6926ee528c970cefdbcde805c03b5fa9e6eedea79ca938df46280ea4d270099"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_municipios_beni/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_municipios_beni/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_municipios_beni/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.566214, -16.418885, -61.527251, -10.381212]
---

# Municipios_beni

Capa vectorial geonode:Municipios_beni de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Municipios_beni`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_municipios_beni`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_municipios_beni)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19
- **Extensión WGS84:** `[-67.566214, -16.418885, -61.527251, -10.381212]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_municipios_beni/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_municipios_beni) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_municipios_beni`).
[^metadata]: Metadatos de geonode:Municipios_beni en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_municipios_beni/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_municipios_beni/datapackage.json`).
