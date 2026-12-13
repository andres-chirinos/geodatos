---
type: "Dataset"
title: "BO_SW_Cuenca_Rocha"
description: "Capa vectorial c_bo:Cuenca_Rocha de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_oieau"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_cuenca_rocha"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_cuenca_rocha)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_cuenca_rocha/metadata.json"
    title: "Metadatos de c_bo:Cuenca_Rocha en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_cuenca_rocha/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "BO_SW_Cuenca_Rocha"
    alt_label:
      - "c_bo:Cuenca_Rocha"
      - "geodatosbolivia_mmaya_oieau_c_bo_cuenca_rocha"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_cuenca_rocha/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 123050
      sha256: "83f9fbef33d1842ec1fd38e2f51f6ad7650f82d1eed4a324869887ce5a122247"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_cuenca_rocha/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 325815
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_cuenca_rocha/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43255
      sha256: "5d296c5a320814d549c085b9be83b138f4247d99c87c10e263250f208e50eeaa"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_oieau.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_cuenca_rocha/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_cuenca_rocha/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_cuenca_rocha/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.536191, -17.870027, -65.574648, -17.231247]
---

# BO_SW_Cuenca_Rocha

Capa vectorial c_bo:Cuenca_Rocha de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo:Cuenca_Rocha`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_cuenca_rocha`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_cuenca_rocha)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.536191, -17.870027, -65.574648, -17.231247]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_cuenca_rocha/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_cuenca_rocha) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_cuenca_rocha`).
[^metadata]: Metadatos de c_bo:Cuenca_Rocha en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_cuenca_rocha/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_cuenca_rocha/datapackage.json`).
