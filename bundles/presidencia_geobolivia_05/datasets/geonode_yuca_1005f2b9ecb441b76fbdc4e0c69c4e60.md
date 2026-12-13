---
type: "Dataset"
title: "Producción de Yuca en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se extienden por las zonas de la Amazonia, los Yungas del Norte y los Valles Cerrados del Departamento. Las zonas de producción con potencial productivo de este cultivo se distribuyen desde los municipios de la zona de los Yungas del Norte a los municipios…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_yuca_1005f2b9ecb441b76fbdc4e0c69c4e60"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_yuca_1005f2b9ecb441b76fbdc4e0c69c4e60)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_yuca_1005f2b9ecb441b76fbdc4e0c69c4e60/metadata.json"
    title: "Metadatos de geonode:yuca_1005f2b9ecb441b76fbdc4e0c69c4e60 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_yuca_1005f2b9ecb441b76fbdc4e0c69c4e60/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Yuca en el Departamento de La Paz"
    alt_label:
      - "geonode:yuca_1005f2b9ecb441b76fbdc4e0c69c4e60"
      - "geodatosbolivia_presidencia_geobolivia_geonode_yuca_1005f2b9ecb441b76fbdc4e0c69c4e60"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_yuca_1005f2b9ecb441b76fbdc4e0c69c4e60/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 784619
      sha256: "aa2dd16ef94f6b91f9b89e174332bae8b1eb936a3d2a22ce9ea01541c71379f7"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_yuca_1005f2b9ecb441b76fbdc4e0c69c4e60/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1937601
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_yuca_1005f2b9ecb441b76fbdc4e0c69c4e60/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 123671
      sha256: "e04df2048756c7ef546cf1d6f1b05802ac34f96f0ce9c22e2a89f1e7a706a2fa"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_yuca_1005f2b9ecb441b76fbdc4e0c69c4e60/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_yuca_1005f2b9ecb441b76fbdc4e0c69c4e60/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_yuca_1005f2b9ecb441b76fbdc4e0c69c4e60/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.211963, -17.312575, -66.732113, -11.849681]
---

# Producción de Yuca en el Departamento de La Paz

Las zonas de producción de este cultivo se extienden por las zonas de la Amazonia, los Yungas del Norte y los Valles Cerrados del Departamento. Las zonas de producción con potencial productivo de este cultivo se distribuyen desde los municipios de la zona de los Yungas del Norte a los municipios de la zona de la Amazonia. Los municipios de Ixiamas, Apolo, Palos Blancos y San Buenaventura son los mas representativos en la producción de yuca en el departamento, juntos hacen el 67% de la producción total.

## Ficha técnica

- **Capa original:** `geonode:yuca_1005f2b9ecb441b76fbdc4e0c69c4e60`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_yuca_1005f2b9ecb441b76fbdc4e0c69c4e60`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_yuca_1005f2b9ecb441b76fbdc4e0c69c4e60)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 29
- **Extensión WGS84:** `[-69.211963, -17.312575, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_yuca_1005f2b9ecb441b76fbdc4e0c69c4e60/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_yuca_1005f2b9ecb441b76fbdc4e0c69c4e60) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_yuca_1005f2b9ecb441b76fbdc4e0c69c4e60`).
[^metadata]: Metadatos de geonode:yuca_1005f2b9ecb441b76fbdc4e0c69c4e60 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_yuca_1005f2b9ecb441b76fbdc4e0c69c4e60/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_yuca_1005f2b9ecb441b76fbdc4e0c69c4e60/datapackage.json`).
