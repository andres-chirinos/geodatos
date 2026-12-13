---
type: "Dataset"
title: "CV_AD_zona_contigua"
description: "Capa vectorial c_cv:zona_contigua de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_zona_contigua"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_zona_contigua)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_zona_contigua/metadata.json"
    title: "Metadatos de c_cv:zona_contigua en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_zona_contigua/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CV_AD_zona_contigua"
    alt_label:
      - "c_cv:zona_contigua"
      - "geodatosbolivia_mmaya_oieau_c_cv_zona_contigua"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_zona_contigua/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6504
      sha256: "91d90205b719c7ff9b47c29b7ef66a98331c1b8ae68778913c9ae0260c620d01"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_zona_contigua/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7816
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_zona_contigua/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25475
      sha256: "0838fc62f955b4e3485818f91c6ad4f1206c4d3c7c138b5f497699b660b217a7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_zona_contigua/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_zona_contigua/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_zona_contigua/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-25.77941, 14.400964, -22.240628, 17.606842]
---

# CV_AD_zona_contigua

Capa vectorial c_cv:zona_contigua de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_cv:zona_contigua`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_cv_zona_contigua`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_zona_contigua)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-25.77941, 14.400964, -22.240628, 17.606842]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_zona_contigua/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_zona_contigua) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_zona_contigua`).
[^metadata]: Metadatos de c_cv:zona_contigua en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_zona_contigua/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_zona_contigua/datapackage.json`).
